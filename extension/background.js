// Chats de IA → Vista limpia + PDF — service worker

// Pantalla de bienvenida: al instalar, y al actualizar cuando cambia la versión
// mayor o menor (1.x → 2.x, 2.0 → 2.1…), para enseñar las novedades. Los parches
// (2.1.1 → 2.1.2) no abren pestaña.
chrome.runtime.onInstalled.addListener(async ({ reason, previousVersion }) => {
  // Fecha de instalación (solo en local) para el aviso anual de donación.
  // A quien viene de la 1.x se le cuenta desde esta actualización.
  try {
    const { installDate } = await chrome.storage.local.get('installDate');
    if (!installDate) await chrome.storage.local.set({ installDate: Date.now() });
  } catch (err) {
    console.warn(err);
  }
  const minor = (v) => (v || '').split('.').slice(0, 2).join('.');
  const bigUpdate = reason === 'update' && previousVersion &&
    minor(previousVersion) !== minor(chrome.runtime.getManifest().version);
  if (reason === 'install' || bigUpdate) {
    const query = bigUpdate ? '?from=' + encodeURIComponent(previousVersion) : '';
    try {
      await chrome.tabs.create({ url: chrome.runtime.getURL('welcome/welcome.html' + query) });
    } catch (err) {
      console.warn(err);
    }
  }
});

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
  })().then(reply, (err) => { console.warn('[IA → PDF]', err); reply(false); });
  return true;
});

chrome.action.onClicked.addListener(async (tab) => {
  if (!tab?.id) return;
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
      try { await addArtifacts(tab.id, data); } catch (err) { console.warn('[IA → PDF] artefactos', err); }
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
    console.warn('[IA → PDF]', err);
    await flashError(tab.id);
  }
});
