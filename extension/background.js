// Chats de IA → Vista limpia + PDF — service worker
// En Chrome es un service worker; en Firefox, una página de fondo que ya carga
// targets.js antes (background.scripts del manifest de Firefox).
if (typeof importScripts === 'function') importScripts('targets.js');

// Pantalla de bienvenida: al instalar, y al actualizar desde la 1.x
// (los usuarios de la versión anterior descubren que ahora vale para cualquier IA).
// En las demás actualizaciones, la página de novedades (si la versión trae notas).
chrome.runtime.onInstalled.addListener(async ({ reason, previousVersion }) => {
  // Fecha de instalación (solo en local) para el aviso anual de donación.
  // A quien viene de la 1.x se le cuenta desde esta actualización.
  try {
    const { installDate } = await chrome.storage.local.get('installDate');
    if (!installDate) await chrome.storage.local.set({ installDate: Date.now() });
  } catch (err) {
    console.warn(err);
  }
  const fromV1 = reason === 'update' && /^1\./.test(previousVersion || '');
  if (reason === 'install' || fromV1) {
    try {
      await chrome.tabs.create({ url: chrome.runtime.getURL('welcome/welcome.html') });
    } catch (err) {
      console.warn(err);
    }
  } else if (reason === 'update') {
    try {
      await maybeShowNews(previousVersion);
    } catch (err) {
      console.warn(err);
    }
  }
});

// Novedades al actualizar: solo si alguna versión posterior a la instalada
// tiene notas (tools/news.py). Un parche sin notas no abre nada. Se abre en
// segundo plano y el usuario puede desactivarla desde la propia página.
function isNewer(a, b) {
  const pa = String(a).split('.').map(Number), pb = String(b).split('.').map(Number);
  for (let i = 0; i < Math.max(pa.length, pb.length); i++) {
    if ((pa[i] || 0) !== (pb[i] || 0)) return (pa[i] || 0) > (pb[i] || 0);
  }
  return false;
}

async function maybeShowNews(previousVersion) {
  const current = chrome.runtime.getManifest().version;
  if (!previousVersion || !isNewer(current, previousVersion)) return;
  const { newsOff } = await chrome.storage.local.get('newsOff');
  if (newsOff) return;
  const versions = (chrome.i18n.getMessage('newsVersions') || '').split(',')
    .filter((v) => v && isNewer(v, previousVersion) && !isNewer(v, current));
  if (!versions.length) return;
  await chrome.tabs.create({
    url: chrome.runtime.getURL(`whatsnew/whatsnew.html?from=${encodeURIComponent(previousVersion)}`),
    active: false
  });
}

async function flashError(tabId) {
  try {
    await chrome.action.setBadgeBackgroundColor({ color: '#d93025', tabId });
    await chrome.action.setBadgeText({ text: '!', tabId });
    await chrome.action.setTitle({ title: chrome.i18n.getMessage('badgeError'), tabId });
    setTimeout(() => {
      chrome.action.setBadgeText({ text: '', tabId }).catch(() => {});
      chrome.action.setTitle({ title: chrome.i18n.getMessage('actionTitle'), tabId }).catch(() => {});
    }, 4000);
  } catch (err) {
    console.warn(err);
  }
}

// ---------------------------------------------------------------------------
// Artefactos de Claude: se pintan en marcos de *.claudeusercontent.com, a los
// que activeTab no da acceso. Con el permiso opcional (lo pide la vista de
// impresión, con un botón) se lee el contenido de esos marcos y se añade.
// ---------------------------------------------------------------------------
const ARTIFACT_ORIGINS = ['https://*.claudeusercontent.com/*'];

async function addArtifacts(tabId, data) {
  if (!data?.artifactFrames) return data;
  if (!(await chrome.permissions.contains({ origins: ARTIFACT_ORIGINS }))) {
    data.artifactsPending = true;
    if (data.artifactPage) data.messages = [];   // fuera de su marco solo hay botones
    return data;
  }
  const results = await chrome.scripting.executeScript({
    target: { tabId, allFrames: true },
    files: ['frames.js', 'extract.js']
  });
  // El marco con más contenido (puede haber un marco «envoltorio» casi vacío)
  const found = results
    .map((r) => r.result)
    .filter((r) => r?.messages?.[0]?.html)
    .map((r) => ({ title: r.title, html: r.messages[0].html, boards: r.messages[0].boards, len: r.messages[0].html.replace(/<[^>]+>/g, '').trim().length }))
    .filter((r) => r.len > 0)
    .sort((a, b) => b.len - a.len)[0];
  delete data.artifactsPending;
  data.artifactFrames = 0;
  if (!found) return data;
  if (data.artifactPage || !data.messages?.length) {
    // Página propia del artefacto: el artefacto es todo el documento
    data.mode = 'artifact';
    if (found.title) data.title = found.title;
    data.messages = [found.boards ? { role: 'content', html: '', boards: found.boards } : { role: 'content', html: found.html }];
  } else if (found.boards) {
    data.messages.push({ role: 'assistant', html: '', artifacts: [{ title: found.title, kind: 'boards', boards: found.boards }] });
  } else {
    data.messages.push({ role: 'assistant', html: '', artifacts: [{ title: found.title, kind: 'html', content: found.html }] });
  }
  return data;
}

// La vista de impresión pide incluir los artefactos tras conceder el permiso
chrome.runtime.onMessage.addListener((msg, sender, reply) => {
  if (msg?.type !== 'addArtifacts' || sender.id !== chrome.runtime.id) return;
  (async () => {
    const key = `doc_${msg.id}`;
    const data = (await chrome.storage.session.get(key))[key];
    if (!data?.tabId) return false;
    await addArtifacts(data.tabId, data);
    await chrome.storage.session.set({ [key]: data });
    return !data.artifactsPending;
  })().then(reply, (err) => { console.warn('[IA → PDF · MD · IA]', err); reply(false); });
  return true;
});

// Páginas que el navegador no deja leer a ninguna extensión: las suyas
// (chrome://, about:, resource:), las de extensiones (también nuestra
// bienvenida) y las tiendas (Chrome Web Store; en Firefox, addons.mozilla.org
// y otros dominios de Mozilla).
function isRestricted(url) {
  return !!url && (/^(chrome|chrome-extension|chrome-search|chrome-untrusted|edge|about|devtools|view-source|moz-extension|resource):/i.test(url) ||
    /^https:\/\/(chromewebstore\.google\.com|chrome\.google\.com\/webstore)\//i.test(url) ||
    /^https:\/\/((discovery\.)?addons\.mozilla\.org|(\w+\.)?accounts\.firefox\.com|support\.mozilla\.org|addons\.cdn\.mozilla\.net)\//i.test(url));
}

// En esas páginas, en vez del «!», el panel lateral explica qué hacer y deja
// elegir «Mis IAs». Abrirlo necesita el clic: se llama sin esperar nada antes.
// Chrome: sidePanel; Firefox: la barra lateral (sidebarAction).
function openPanel(tab) {
  const sidebar = globalThis.browser?.sidebarAction;
  const open = chrome.sidePanel?.open ? chrome.sidePanel.open({ windowId: tab.windowId })
    : sidebar?.open ? (sidebar.setPanel({ windowId: tab.windowId, panel: chrome.runtime.getURL('options/panel.html') }).catch(() => {}), sidebar.open())
    : Promise.reject(new Error('sin panel lateral'));
  return open.then(() => true, (err) => {
    console.warn('[IA → PDF · MD · IA] panel', err);
    return false;
  });
}

chrome.action.onClicked.addListener(async (tab) => {
  if (!tab?.id) return;
  if (isRestricted(tab.url)) {
    if (!(await openPanel(tab))) await flashError(tab.id);
    return;
  }
  try {
    await chrome.action.setBadgeBackgroundColor({ color: '#1a73e8', tabId: tab.id });
    await chrome.action.setBadgeText({ text: '…', tabId: tab.id });

    const [injection] = await chrome.scripting.executeScript({
      target: { tabId: tab.id },
      files: ['extract.js']
    });
    const data = injection?.result;
    if (data?.artifactFrames) {
      data.tabId = tab.id;
      try { await addArtifacts(tab.id, data); } catch (err) { console.warn('[IA → PDF · MD · IA] artefactos', err); }
    }
    await chrome.action.setBadgeText({ text: '', tabId: tab.id });

    if (!data || !(data.messages?.length || data.artifactsPending)) {
      await flashError(tab.id);
      return;
    }

    const id = `${Date.now()}-${Math.random().toString(36).slice(2, 8)}`;
    await chrome.storage.session.set({ [`doc_${id}`]: data });
    await chrome.tabs.create({
      url: chrome.runtime.getURL(`print/print.html?id=${id}`),
      index: tab.index + 1,
      openerTabId: tab.id
    });
  } catch (err) {
    // Sin acceso a la página (p. ej. una que Chrome protege y no reconocimos)
    console.warn('[IA → PDF · MD · IA]', err);
    await chrome.action.setBadgeText({ text: '', tabId: tab.id }).catch(() => {});
    if (!(await openPanel(tab))) await flashError(tab.id);
  }
});

// ---------------------------------------------------------------------------
// Pasar el chat a otra IA: la vista de impresión ya copió el Markdown al
// portapapeles; aquí se abre la IA (o se usa su pestaña abierta) y, con el
// permiso de esa web, se pone en su campo de texto un botón «Pegar aquí».
// Nada se envía solo: el usuario pulsa el botón y después envía él.
// ---------------------------------------------------------------------------

// Se ejecuta en la página de la IA (aislado de sus scripts)
function pasteButton(md, prompt, o) {
  const ID = 'ai-pdf-paste';
  document.getElementById(ID)?.remove();
  const visible = (el) => {
    const r = el.getBoundingClientRect();
    return r.width > 60 && r.height > 12 && getComputedStyle(el).visibility !== 'hidden';
  };
  const find = () => {
    for (const s of o.selectors) {
      let els = [];
      try { els = [...document.querySelectorAll(s)].filter(visible); } catch {}
      if (els.length) return els[els.length - 1];
    }
    return null;
  };
  const host = document.createElement('div');
  host.id = ID;
  host.style.cssText = 'position:fixed;z-index:2147483647;left:0;top:0;display:none';
  const root = host.attachShadow({ mode: 'closed' });
  root.innerHTML = `<style>
    .pill{display:flex;align-items:center;gap:2px;font:600 13px/1.2 system-ui,sans-serif;background:#1a73e8;color:#fff;
      border-radius:999px;box-shadow:0 4px 14px rgba(0,0,0,.25);padding:2px}
    button{font:inherit;color:inherit;background:none;border:0;cursor:pointer;border-radius:999px;padding:7px 12px}
    button:hover{background:rgba(255,255,255,.18)}
    .x{padding:7px 9px;opacity:.85}
  </style><div class="pill"><button class="go"></button><button class="x">✕</button></div>`;
  const go = root.querySelector('.go');
  go.append(o.label);
  root.querySelector('.x').title = o.close;
  root.querySelector('.x').setAttribute('aria-label', o.close);
  document.documentElement.appendChild(host);

  let input = null;
  const start = Date.now();
  const stop = () => { clearInterval(timer); host.remove(); };
  const place = () => {
    if (!input?.isConnected || !visible(input)) input = find();
    if (!input) {
      host.style.display = 'none';
      if (Date.now() - start > 90000) stop();
      return;
    }
    const r = input.getBoundingClientRect();
    host.style.display = '';
    const h = host.offsetHeight || 36;
    host.style.left = `${Math.max(8, r.left)}px`;
    host.style.top = `${r.top - h - 10 > 8 ? r.top - h - 10 : r.bottom + 10}px`;
  };
  const timer = setInterval(place, 400);
  place();

  root.querySelector('.x').addEventListener('click', stop);
  // Escribe texto en el cuadro, sea textarea o editor enriquecido
  const insertText = async (str) => {
    if (input instanceof HTMLTextAreaElement || input instanceof HTMLInputElement) {
      const proto = input instanceof HTMLTextAreaElement ? HTMLTextAreaElement.prototype : HTMLInputElement.prototype;
      Object.getOwnPropertyDescriptor(proto, 'value').set.call(input, (input.value ? `${input.value}\n\n` : '') + str);
      input.dispatchEvent(new Event('input', { bubbles: true }));
      return;
    }
    const dt = new DataTransfer();
    dt.setData('text/plain', str);
    const before = input.textContent.length;
    input.dispatchEvent(new ClipboardEvent('paste', { clipboardData: dt, bubbles: true, cancelable: true }));
    // Editores que no atienden un pegado sintético (algunos, como el de
    // Gemini, lo procesan un instante después: se espera antes de insertar)
    await new Promise((r) => setTimeout(r, 300));
    if (input.isConnected && input.textContent.length === before) {
      input.focus();
      document.execCommand('insertText', false, str);
    }
  };
  go.addEventListener('click', async () => {
    input = find() || input;
    if (!input) return;
    input.focus();
    // El chat va limpio como adjunto .md y la instrucción, escrita en el cuadro.
    // Si la web no recoge el archivo (nadie cancela el pegado), va como texto.
    const dt = new DataTransfer();
    dt.items.add(new File([md], o.fileName, { type: 'text/markdown' }));
    const taken = !input.dispatchEvent(new ClipboardEvent('paste', { clipboardData: dt, bubbles: true, cancelable: true }));
    if (taken) {
      if (prompt) {
        await new Promise((r) => setTimeout(r, 300));
        input = find() || input;
        input.focus();
        await insertText(prompt);
      }
    } else {
      await insertText(prompt ? `${prompt}\n\n${md}` : md);
    }
    stop();
  });
}

function targetTabMatches(tg, url) {
  return !tg.exclude || !new RegExp(tg.exclude).test(url || '');
}

async function waitLoaded(tabId) {
  for (let i = 0; i < 60; i++) {
    const tab = await chrome.tabs.get(tabId);
    if (tab.status === 'complete' && /^https:/.test(tab.url || tab.pendingUrl || '')) return tab;
    await new Promise((r) => setTimeout(r, 300));
  }
  return chrome.tabs.get(tabId);
}

async function transfer(msg, sender) {
  const tg = AI_TARGETS.find((x) => x.id === msg.target);
  if (!tg) return 'error';
  const granted = await chrome.permissions.contains({ origins: tg.origins });
  let tab = null;
  if (msg.reuse && granted) {
    const tabs = (await chrome.tabs.query({ url: tg.tabs || tg.origins })).filter((x) => targetTabMatches(tg, x.url));
    tab = tabs.sort((a, b) => (b.lastAccessed || 0) - (a.lastAccessed || 0))[0] || null;
  }
  if (tab) {
    await chrome.tabs.update(tab.id, { active: true });
    await chrome.windows.update(tab.windowId, { focused: true });
  } else {
    const from = sender.tab;
    tab = await chrome.tabs.create({ url: tg.url, ...(from ? { index: from.index + 1, windowId: from.windowId } : {}) });
  }
  if (!granted) return 'clipboard';
  try {
    await waitLoaded(tab.id);
    await chrome.scripting.executeScript({
      target: { tabId: tab.id },
      func: pasteButton,
      args: [msg.md, msg.prompt || '', {
        selectors: [...(tg.input || []), ...AI_INPUT_FALLBACK],
        label: chrome.i18n.getMessage('pasteHere'),
        close: chrome.i18n.getMessage('pasteClose'),
        fileName: msg.fileName || 'chat.md'
      }]
    });
    return 'button';
  } catch (err) {
    console.warn('[IA → PDF · MD · IA] pegar', err);
    return 'clipboard';
  }
}

chrome.runtime.onMessage.addListener((msg, sender, reply) => {
  if (msg?.type !== 'transfer' || sender.id !== chrome.runtime.id) return;
  transfer(msg, sender).then(reply, (err) => { console.warn('[IA → PDF · MD · IA]', err); reply('error'); });
  return true;
});
