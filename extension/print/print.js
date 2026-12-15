// Chats de IA → Vista limpia + PDF — vista de impresión
'use strict';

const t = (key, ...subs) => chrome.i18n.getMessage(key, subs) || key;

// ---------------------------------------------------------------------------
// Saneado: solo se conservan etiquetas y atributos de contenido.
// ---------------------------------------------------------------------------
const ALLOWED_TAGS = new Set([
  'p', 'br', 'hr', 'span', 'div', 'section', 'article',
  'h1', 'h2', 'h3', 'h4', 'h5', 'h6',
  'strong', 'b', 'em', 'i', 'u', 's', 'del', 'ins', 'mark', 'sub', 'sup', 'small', 'kbd', 'abbr', 'cite', 'q',
  'ul', 'ol', 'li', 'dl', 'dt', 'dd',
  'blockquote', 'pre', 'code', 'samp',
  'table', 'thead', 'tbody', 'tfoot', 'tr', 'th', 'td', 'caption', 'colgroup', 'col',
  'a', 'img', 'figure', 'figcaption', 'picture', 'details', 'summary',
  // MathML
  'math', 'semantics', 'annotation', 'mrow', 'mi', 'mn', 'mo', 'ms', 'mtext', 'mspace', 'msub', 'msup',
  'msubsup', 'mfrac', 'msqrt', 'mroot', 'mover', 'munder', 'munderover', 'mtable', 'mtr', 'mtd',
  'mstyle', 'mpadded', 'mphantom', 'menclose', 'mfenced', 'mmultiscripts', 'mprescripts', 'none'
]);
const ALLOWED_ATTRS = new Set([
  'href', 'src', 'alt', 'title', 'colspan', 'rowspan', 'start', 'reversed', 'type', 'open',
  'data-lang', 'data-orig', 'display', 'mathvariant', 'stretchy', 'fence', 'separator', 'lspace', 'rspace',
  'accent', 'accentunder', 'encoding', 'columnalign', 'rowalign', 'width', 'height', 'depth',
  'linethickness', 'scriptlevel', 'displaystyle', 'movablelimits', 'notation', 'minsize', 'maxsize', 'largeop', 'symmetric'
]);
const DROP_WITH_CONTENT = new Set(['script', 'style', 'iframe', 'object', 'embed', 'svg', 'canvas', 'video', 'audio', 'form', 'button', 'input', 'textarea', 'select', 'link', 'meta', 'noscript', 'template']);

function sanitize(html) {
  const doc = new DOMParser().parseFromString(`<body>${html}</body>`, 'text/html');
  const walk = (node) => {
    for (const child of [...node.childNodes]) {
      if (child.nodeType === Node.COMMENT_NODE) { child.remove(); continue; }
      if (child.nodeType !== Node.ELEMENT_NODE) continue;
      const tag = child.localName;
      if (DROP_WITH_CONTENT.has(tag)) { child.remove(); continue; }
      walk(child);
      if (!ALLOWED_TAGS.has(tag)) {
        // desenvolver: conservar los hijos
        child.replaceWith(...child.childNodes);
        continue;
      }
      for (const attr of [...child.attributes]) {
        const name = attr.name.toLowerCase();
        if (!ALLOWED_ATTRS.has(name)) { child.removeAttribute(attr.name); continue; }
        if ((name === 'href' || name === 'src' || name === 'data-orig') && !/^(https?:|data:image\/(png|jpe?g|gif|webp);)/i.test(attr.value)) {
          child.removeAttribute(attr.name);
        }
      }
      if (tag === 'img' && !child.getAttribute('src')) { child.remove(); continue; }
      if (tag === 'a') { child.setAttribute('target', '_blank'); child.setAttribute('rel', 'noopener noreferrer'); }
    }
  };
  walk(doc.body);
  // Quitar divs/spans vacíos que deja la interfaz
  doc.body.querySelectorAll('div, span, p').forEach((n) => {
    if (!n.textContent.trim() && !n.querySelector('img, math, br, hr, table')) n.remove();
  });
  return doc.body;
}

// ---------------------------------------------------------------------------
// Opciones (se recuerdan entre usos)
// ---------------------------------------------------------------------------
const OPTS = { prompts: true, labels: true, compact: false, dark: false, credit: true, toc: true, font: 'normal' };

function applyOpts(o) {
  document.body.classList.toggle('no-prompts', !o.prompts);
  document.body.classList.toggle('no-labels', !o.labels);
  document.body.classList.toggle('compact', o.compact);
  document.body.classList.toggle('dark', o.dark);
  document.body.classList.toggle('no-credit', !o.credit);
  document.body.classList.toggle('no-toc', !o.toc);
  buildToc();
  document.body.classList.remove('font-small', 'font-normal', 'font-large');
  document.body.classList.add(`font-${o.font}`);
}

// Estado actual de las opciones (también para la exportación a Markdown)
let currentOpts = { ...OPTS };
let currentSite = '';

async function initOpts() {
  let o = { ...OPTS };
  try { o = { ...OPTS, ...(await chrome.storage.local.get(OPTS)) }; } catch {}
  const map = { optPrompts: 'prompts', optLabels: 'labels', optCompact: 'compact', optDark: 'dark', optCredit: 'credit', optToc: 'toc' };
  for (const [id, key] of Object.entries(map)) {
    const el = document.getElementById(id);
    el.checked = o[key];
    el.addEventListener('change', async () => {
      o[key] = el.checked; applyOpts(o);
      try { await chrome.storage.local.set({ [key]: el.checked }); } catch {}
    });
  }
  const font = document.getElementById('optFont');
  font.value = o.font;
  font.addEventListener('change', async () => {
    o.font = font.value; applyOpts(o);
    try { await chrome.storage.local.set({ font: font.value }); } catch {}
  });
  applyOpts(o);
  currentOpts = o;

  // El PDF siempre sale en claro
  let wasDark = false;
  window.addEventListener('beforeprint', () => { wasDark = document.body.classList.contains('dark'); document.body.classList.remove('dark'); });
  window.addEventListener('afterprint', () => { if (wasDark) document.body.classList.add('dark'); });
}

// ---------------------------------------------------------------------------
// Páginas de un diseño de Claude: cada una en un iframe aislado (sin scripts),
// reducida para caber en el ancho y, al imprimir, en una hoja.
// ---------------------------------------------------------------------------
const PRINT_W = 680, PRINT_H = 880;   // px útiles de un A4/Carta con los márgenes de @page (y sitio para el crédito)

function renderBoard(b) {
  const box = document.createElement('div');
  box.className = 'board';
  const f = document.createElement('iframe');
  f.setAttribute('sandbox', '');
  f.setAttribute('scrolling', 'no');
  f.title = '';
  // Que los fondos (círculos, bandas de color…) también salgan al imprimir
  f.srcdoc = b.html.replace(/<head>/i, '<head><style>*{-webkit-print-color-adjust:exact;print-color-adjust:exact}</style>');
  box.style.setProperty('--w', b.w);
  box.style.setProperty('--h', b.h);
  box.style.setProperty('--sp', Math.min(1, PRINT_W / b.w, PRINT_H / b.h));
  box.appendChild(f);
  return box;
}

function fitBoards() {
  document.querySelectorAll('.board').forEach((box) => {
    const avail = box.parentElement.clientWidth || 700;
    box.style.setProperty('--s', Math.min(1, avail / Number(box.style.getPropertyValue('--w'))));
  });
}
window.addEventListener('resize', fitBoards);

// ---------------------------------------------------------------------------
// Artefactos (Claude): documentos, código, SVG y HTML
// ---------------------------------------------------------------------------
function renderArtifact(a) {
  const box = document.createElement('section');
  box.className = 'artifact';
  box.artifact = a;   // para el .zip: el original, tal cual
  const head = document.createElement('div');
  head.className = 'artifact-title';
  head.textContent = a.title || '';
  box.appendChild(head);
  const content = String(a.content || '');
  if (a.kind === 'boards') {
    for (const b of a.boards || []) box.appendChild(renderBoard(b));
  } else if (a.kind === 'markdown' && window.marked) {
    const html = marked.parse(content, { gfm: true })
      .replace(/<pre><code class="language-([\w+#-]+)">/g, '<pre data-lang="$1"><code>');
    box.append(...sanitize(html).childNodes);
  } else if (a.kind === 'html') {
    // Sin scripts ni estilos: se conserva el contenido (texto, tablas, imágenes)
    const doc = new DOMParser().parseFromString(content, 'text/html');
    box.append(...sanitize(doc.body ? doc.body.innerHTML : content).childNodes);
  } else if (a.kind === 'svg') {
    // Como imagen: un SVG dentro de <img> no ejecuta nada
    const img = document.createElement('img');
    img.alt = a.title || '';
    img.src = `data:image/svg+xml;charset=utf-8,${encodeURIComponent(content)}`;
    box.appendChild(img);
  } else {
    const pre = document.createElement('pre');
    const code = document.createElement('code');
    if (a.lang) pre.setAttribute('data-lang', a.lang);
    code.textContent = content.replace(/\n$/, '');
    pre.appendChild(code);
    box.appendChild(pre);
  }
  return box;
}

// ---------------------------------------------------------------------------
// Desplegable de hilos o ramas: «Todos», «Ninguno» y una casilla por cada uno.
// Lo que se desmarca se oculta en la vista, el PDF, el .md y el .zip.
// ---------------------------------------------------------------------------
function picker(label, names, items, section) {
  const det = document.createElement('details');
  det.className = 'pick';
  const sum = document.createElement('summary');
  det.appendChild(sum);
  const menu = document.createElement('div');
  menu.className = 'pick-menu';
  const row = document.createElement('div');
  row.className = 'pick-all';
  const boxes = [];
  const update = () => {
    const on = boxes.filter((b) => b.checked).length;
    boxes.forEach((b, i) => { items[i].hidden = !b.checked; });
    section.hidden = !on;
    buildToc();
    sum.textContent = `${label} (${on}/${boxes.length}) `;
    const beta = document.createElement('span');
    beta.className = 'beta';
    beta.textContent = t('beta');
    beta.title = t('betaHint');
    sum.appendChild(beta);
  };
  for (const [key, val] of [['pickAll', true], ['pickNone', false]]) {
    const b = document.createElement('button');
    b.type = 'button';
    b.textContent = t(key);
    b.addEventListener('click', () => { boxes.forEach((x) => { x.checked = val; }); update(); });
    row.appendChild(b);
  }
  menu.appendChild(row);
  names.forEach((name) => {
    const l = document.createElement('label');
    const c = document.createElement('input');
    c.type = 'checkbox';
    c.checked = true;
    c.addEventListener('change', update);
    boxes.push(c);
    const span = document.createElement('span');
    span.textContent = name;
    l.append(c, span);
    menu.appendChild(l);
  });
  det.appendChild(menu);
  document.getElementById('pickers').appendChild(det);
  update();
}

// ---------------------------------------------------------------------------
// Render
// ---------------------------------------------------------------------------
// ---------------------------------------------------------------------------
// Índice con enlaces (2.2.10): una entrada por pregunta (o, si se ocultan mis
// mensajes, por la respuesta que la sigue) y por cada hilo o rama visible.
// Los enlaces internos se conservan en el PDF de Chrome y en el .md.
// ---------------------------------------------------------------------------
let tocSeq = 0;
function buildToc() {
  const nav = document.getElementById('toc');
  const box = document.getElementById('messages');
  if (!nav || !box) return;
  const prompts = !document.body.classList.contains('no-prompts');
  const short = (s) => { s = s.replace(/\s+/g, ' ').trim(); return s.length > 90 ? `${s.slice(0, 88).trimEnd()}…` : s; };
  const entries = [];
  for (const el of box.querySelectorAll(':scope > section.msg.user, :scope > .extra')) {
    if (el.matches('.extra')) {
      if (el.hidden) continue;
      const groups = [...el.querySelectorAll('.extra-group')].filter((g) => !g.hidden);
      entries.push({ text: el.querySelector('.extra-title').textContent, target: el.querySelector('.extra-title'), sub: groups.map((g) => ({ text: g.querySelector('.extra-head').textContent, target: g.querySelector('.extra-head') })) });
      continue;
    }
    const target = prompts ? el : el.nextElementSibling?.matches('section.msg.assistant') ? el.nextElementSibling : null;
    const text = short(el.querySelector('.body')?.textContent || '');
    if (target && text) entries.push({ text, target });
  }
  nav.replaceChildren();
  const count = entries.reduce((a, e) => a + 1 + (e.sub?.length || 0), 0);
  nav.hidden = count < 2;
  if (nav.hidden) return;
  const h = document.createElement('h2');
  h.className = 'toc-title';
  h.textContent = t('toc');
  nav.appendChild(h);
  const list = (items) => {
    const ol = document.createElement('ol');
    for (const e of items) {
      if (!e.target.id) e.target.id = `toc-${++tocSeq}`;
      const li = document.createElement('li');
      const a = document.createElement('a');
      a.href = `#${e.target.id}`;
      a.textContent = e.text;
      li.appendChild(a);
      if (e.sub?.length) li.appendChild(list(e.sub));
      ol.appendChild(li);
    }
    return ol;
  };
  nav.appendChild(list(entries));
}

function render(data) {
  currentSite = data.site || '';
  const lang = (chrome.i18n.getUILanguage() || 'es').split('-')[0];
  document.documentElement.lang = data.lang || lang;

  const title = document.getElementById('docTitle');
  title.textContent = data.title;
  document.title = data.title;
  title.addEventListener('input', () => { document.title = title.textContent.trim() || data.title; });

  const meta = document.getElementById('docMeta');
  const date = new Date(data.date).toLocaleString(chrome.i18n.getUILanguage(), { dateStyle: 'long', timeStyle: 'short' });
  const parts = [data.site, date];
  if (data.mode === 'chat') parts.push(t('messagesCount', String(data.messages.length)));
  if (data.mode === 'selection') parts.push(t('modeSelection'));
  if (data.mode === 'page') parts.push(t('modePage'));
  meta.textContent = parts.join(' · ') + ' · ';
  const link = document.createElement('a');
  link.href = /^https?:/.test(data.url) ? data.url : '#';
  link.textContent = t('source');
  link.target = '_blank'; link.rel = 'noopener noreferrer';
  meta.appendChild(link);

  const box = document.getElementById('messages');
  const roleName = { user: t('roleUser'), assistant: data.site && data.mode === 'chat' ? data.site : t('roleAssistant'), content: t('roleContent') };
  // Un mensaje: HTML ya limpio de la página, o Markdown (API: ramas, Claude Code)
  const messageBox = (m, md2html) => {
    const wrap = document.createElement('section');
    wrap.className = `msg ${m.role}`;
    if (m.role !== 'content') {
      const who = document.createElement('div');
      who.className = 'who';
      who.textContent = roleName[m.role] || m.role;
      wrap.appendChild(who);
    }
    const body = document.createElement('div');
    body.className = 'body';
    body.append(...sanitize(m.html ?? md2html(m.md)).childNodes);
    for (const b of m.boards || []) body.appendChild(renderBoard(b));
    for (const a of m.artifacts || []) body.appendChild(renderArtifact(a));
    wrap.appendChild(body);
    return wrap;
  };
  const mdHtml = (md) => (window.marked ? marked.parse(md || '', { gfm: true })
    .replace(/<pre><code class="language-([\w+#-]+)">/g, '<pre data-lang="$1"><code>') : '');
  for (const m of data.messages) box.appendChild(messageBox(m, mdHtml));
  // Hilos (proyectos de Claude Code) y ramas (al editar o regenerar), al final,
  // con un desplegable para elegir cuáles: todos, ninguno o uno a uno
  const extra = (kind, title, label, groups) => {
    const sec = document.createElement('section');
    sec.className = `extra ${kind}`;
    const h = document.createElement('h2');
    h.className = 'extra-title';
    h.textContent = title;
    sec.appendChild(h);
    const items = groups.map((g) => {
      const wrap = document.createElement('div');
      wrap.className = 'extra-group';
      const head = document.createElement('h3');
      head.className = 'extra-head';
      head.textContent = g.head;
      wrap.appendChild(head);
      for (const m of g.messages) wrap.appendChild(messageBox(m, mdHtml));
      sec.appendChild(wrap);
      return wrap;
    });
    box.appendChild(sec);
    picker(label, groups.map((g) => g.head), items, sec);
  };
  if (data.threads?.length) {
    extra('threads', t('threadsTitle'), t('optThreads'), data.threads.map((th) => ({ head: th.title, messages: th.messages })));
  }
  if (data.branches?.length) {
    extra('branches', t('branchesTitle'), t('optBranches'), data.branches.map((b, i) => ({
      head: t('branchHead').replace('{n}', String(i + 2)).replace('{from}', String(b.from)), messages: b.messages
    })));
  }
  if (data.mode !== 'chat') document.getElementById('optPrompts').closest('label').hidden = true;
  // Página propia de un diseño: en papel, solo sus páginas (sin cabecera)
  if (data.mode === 'artifact' && data.messages.every((m) => m.boards?.length)) document.body.classList.add('only-boards');

  // Artefacto de Claude abierto pero sin permiso para leer su marco
  if (data.artifactsPending) {
    const bar = document.getElementById('artifactBar');
    bar.hidden = false;
    document.getElementById('artifactGo').addEventListener('click', async () => {
      try {
        const ok = await chrome.permissions.request({ origins: ['https://*.claudeusercontent.com/*'] });
        if (!ok) return;
        const id = new URLSearchParams(location.search).get('id');
        if (await chrome.runtime.sendMessage({ type: 'addArtifacts', id })) location.reload();
      } catch (err) {
        console.warn(err);
      }
    });
  }

  buildToc();
  fitBoards();

  // Resaltado de código
  if (window.hljs) {
    box.querySelectorAll('pre code').forEach((code) => {
      const lang = code.parentElement.getAttribute('data-lang');
      if (lang && hljs.getLanguage(lang)) code.classList.add(`language-${lang}`);
      try { hljs.highlightElement(code); } catch {}
    });
  }
}

// ---------------------------------------------------------------------------
// Avisos de donación (1 vez por cada año desde la instalación) y de valoración
// (cada 5 usos). Todo se cuenta en local: nada sale del navegador.
// ---------------------------------------------------------------------------
const REVIEW_URL = 'https://chromewebstore.google.com/detail/debjfadjodahfmiabgdclllhgoggaiap/reviews';
const YEAR_MS = 365.25 * 24 * 3600 * 1000;

async function maybeAsk() {
  const st = await chrome.storage.local.get({
    installDate: 0, uses: 0, donateYearsShown: 0, reviewDone: false, reviewShown: 0
  });
  const uses = st.uses + 1;
  const update = { uses };
  if (!st.installDate) update.installDate = Date.now();
  const years = st.installDate ? Math.floor((Date.now() - st.installDate) / YEAR_MS) : 0;

  if (years >= 1 && st.donateYearsShown < years) {
    update.donateYearsShown = years;          // solo una vez por año
    await chrome.storage.local.set(update);
    const dlg = document.getElementById('donateDialog');
    document.getElementById('donateGo').href = 'https://paypal.me/gofiodesign';
    document.getElementById('donateGo').addEventListener('click', () => dlg.close());
    document.getElementById('donateLater').addEventListener('click', () => dlg.close());
    dlg.showModal();
    return;                                   // no mostrar dos avisos a la vez
  }

  if (!st.reviewDone && uses % 5 === 0) {
    const shown = st.reviewShown + 1;
    update.reviewShown = shown;
    await chrome.storage.local.set(update);
    const bar = document.getElementById('reviewBar');
    const never = document.getElementById('reviewNever');
    const done = async () => { bar.hidden = true; try { await chrome.storage.local.set({ reviewDone: true }); } catch {} };
    document.getElementById('reviewGo').href = REVIEW_URL;
    document.getElementById('reviewGo').addEventListener('click', done);
    document.getElementById('reviewLater').addEventListener('click', () => { bar.hidden = true; });
    if (shown >= 3) { never.hidden = false; never.addEventListener('click', done); }
    bar.hidden = false;
    return;
  }

  await chrome.storage.local.set(update);
}

// ---------------------------------------------------------------------------
// Markdown: descargar y copiar (lo mismo que se ve, con las opciones actuales)
// ---------------------------------------------------------------------------
function markdown(extra = {}) {
  const { prompts, labels, credit, toc } = currentOpts;
  const name = `[${t('extShortName')}](${t('moreUrl')})`;
  const creditNote = t('mdCredit').replace('{ai}', currentSite || 'IA').replace('{name}', name);
  return toMarkdown(document.getElementById('doc'), {
    prompts: prompts || document.getElementById('optPrompts').closest('label').hidden,
    labels, credit, toc, creditNote, image: t('mdImage'), design: t('mdDesign'), ...extra
  });
}

function baseName() {
  const title = document.getElementById('docTitle').textContent.trim() || 'chat';
  return title.replace(/[\\/:*?"<>|\u0000-\u001f]+/g, ' ').replace(/\s+/g, ' ').trim().slice(0, 120) || 'chat';
}
const fileName = () => `${baseName()}.md`;

function download(blob, name) {
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = name;
  document.body.appendChild(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 10000);
}

// ---------------------------------------------------------------------------
// .zip: el .md con las imágenes, los diseños y los artefactos como archivos
// ---------------------------------------------------------------------------
const MIME_EXT = { 'image/png': 'png', 'image/jpeg': 'jpg', 'image/gif': 'gif', 'image/webp': 'webp', 'image/svg+xml': 'svg' };
const LANG_EXT = { javascript: 'js', typescript: 'ts', python: 'py', jsx: 'jsx', tsx: 'tsx', html: 'html', css: 'css',
  json: 'json', bash: 'sh', shell: 'sh', sql: 'sql', java: 'java', csharp: 'cs', cpp: 'cpp', c: 'c', go: 'go',
  rust: 'rs', ruby: 'rb', php: 'php', swift: 'swift', kotlin: 'kt', yaml: 'yml', xml: 'xml', mermaid: 'mmd', markdown: 'md' };

function dataBytes(src) {
  const m = /^data:([^;,]+)((?:;[^,]*)*),(.*)$/s.exec(src);
  if (!m) return null;
  const mime = m[1].toLowerCase();
  if (!MIME_EXT[mime]) return null;
  if (/;base64/i.test(m[2])) {
    const bin = atob(m[3]);
    const out = new Uint8Array(bin.length);
    for (let i = 0; i < bin.length; i++) out[i] = bin.charCodeAt(i);
    return { mime, bytes: out };
  }
  return { mime, bytes: new TextEncoder().encode(decodeURIComponent(m[3])) };
}

async function imageBytes(src) {
  if (/^data:/i.test(src)) return dataBytes(src);
  try {
    const r = await fetch(src, { credentials: 'include' });
    const b = r.ok && await r.blob();
    if (!b || !MIME_EXT[b.type]) return null;
    return { mime: b.type, bytes: new Uint8Array(await b.arrayBuffer()) };
  } catch { return null; }
}

const safeName = (s, fallback) => (s || '').replace(/[\\/:*?"<>|\u0000-\u001f]+/g, ' ').replace(/\s+/g, ' ').trim().slice(0, 80) || fallback;

async function zipFiles() {
  const doc = document.getElementById('doc');
  const files = [];
  const paths = new Map();   // elemento → ruta dentro del zip
  const bySrc = new Map();   // la misma imagen, un solo archivo
  let nImg = 0, nDesign = 0;
  for (const img of doc.querySelectorAll('img')) {
    const src = img.getAttribute('src') || '';
    if (!bySrc.has(src)) {
      const got = await imageBytes(src);
      let path = null;
      if (got) {
        path = `images/image-${String(++nImg).padStart(2, '0')}.${MIME_EXT[got.mime]}`;
        files.push({ name: path, data: got.bytes });
      }
      bySrc.set(src, path);
    }
  }
  for (const board of doc.querySelectorAll('.board')) {
    const html = board.querySelector('iframe')?.srcdoc;
    if (!html) continue;
    const path = `designs/design-${++nDesign}.html`;
    files.push({ name: path, data: html });
    paths.set(board, path);
  }
  const used = new Set();
  for (const box of doc.querySelectorAll('section.artifact')) {
    const a = box.artifact;
    if (!a || a.kind === 'boards' || !a.content) continue;
    const ext = { markdown: 'md', html: 'html', svg: 'svg' }[a.kind] || LANG_EXT[(a.lang || '').toLowerCase()] || (/^\w{1,5}$/.test(a.lang || '') ? a.lang : 'txt');
    let name = safeName(a.title, 'artifact').replace(/\.\w{1,5}$/, '');
    for (let k = 2; used.has(`${name}.${ext}`); k++) name = `${safeName(a.title, 'artifact').replace(/\.\w{1,5}$/, '')} (${k})`;
    used.add(`${name}.${ext}`);
    files.push({ name: `artifacts/${name}.${ext}`, data: String(a.content) });
  }
  // Markdown copia los nodos en línea: las imágenes se buscan por su src
  const asset = (el) => paths.get(el) || (el.localName === 'img' && bySrc.get(el.getAttribute('src') || '')) || null;
  files.unshift({ name: fileName(), data: markdown({ asset }) });
  const root = baseName();
  return files.map((f) => ({ ...f, name: `${root}/${f.name}` }));
}

function initMarkdown() {
  document.getElementById('mdDownload').addEventListener('click', () => {
    download(new Blob([markdown()], { type: 'text/markdown;charset=utf-8' }), fileName());
  });
  const zip = document.getElementById('zipDownload');
  zip.addEventListener('click', async () => {
    if (zip.disabled) return;
    zip.disabled = true;
    try {
      download(makeZip(await zipFiles()), `${baseName()}.zip`);
    } catch (err) {
      console.warn('[IA → PDF · MD · IA] zip', err);
    } finally {
      zip.disabled = false;
    }
  });
  const copy = document.getElementById('mdCopy');
  copy.addEventListener('click', async () => {
    try {
      await navigator.clipboard.writeText(markdown());
      copy.textContent = t('mdCopied');
      copy.classList.add('done');
      setTimeout(() => { copy.textContent = t('mdCopy'); copy.classList.remove('done'); }, 2000);
    } catch (err) {
      console.warn(err);
    }
  });
}

// ---------------------------------------------------------------------------
// Pasar el chat a otra IA: botones de las IAs marcadas en «Mis IAs». Al pulsar
// uno se copia el Markdown (con una instrucción para la IA) y se abre esa IA;
// con el permiso de su web aparece allí un botón «Pegar aquí».
// ---------------------------------------------------------------------------
const SEND = { aiTargets: [], reuseTab: true, handoff: true };
let sendOpts = { ...SEND };

// La instrucción va aparte: si el chat es largo, la IA recibe el .md limpio
// como adjunto y la instrucción escrita en su cuadro de texto
function handoffPrompt(tg) {
  return sendOpts.handoff ? t(tg.code ? 'handoffCode' : 'handoffPrompt').replace('{ai}', currentSite || 'IA') : '';
}

async function sendTo(tg) {
  const status = document.getElementById('sendStatus');
  const md = markdown();
  const prompt = handoffPrompt(tg);
  try { await navigator.clipboard.writeText(prompt ? `${prompt}\n\n${md}` : md); } catch (err) { console.warn(err); }
  let res = 'error';
  try {
    res = await chrome.runtime.sendMessage({ type: 'transfer', target: tg.id, md, prompt, reuse: sendOpts.reuseTab, fileName: fileName() });
  } catch (err) { console.warn(err); }
  status.textContent = t(res === 'button' ? 'sentButton' : 'sentClipboard').replace('{ai}', tg.name);
}

function renderSendButtons() {
  const box = document.getElementById('sendButtons');
  box.replaceChildren();
  const chosen = AI_TARGETS.filter((tg) => sendOpts.aiTargets.includes(tg.id));
  for (const tg of chosen) {
    const b = document.createElement('button');
    b.type = 'button';
    b.className = `send-btn${tg.mode ? ' mode' : ''}`;
    b.textContent = tg.name;
    b.addEventListener('click', () => sendTo(tg));
    box.appendChild(b);
  }
  if (!chosen.length) {
    const b = document.createElement('button');
    b.type = 'button';
    b.className = 'send-empty';
    b.textContent = t('noTargets');
    b.addEventListener('click', () => toggleAiMenu(true));
    box.appendChild(b);
  }
}

let aiMenuReady = false;
function toggleAiMenu(open) {
  const box = document.getElementById('aiInline');
  const btn = document.getElementById('aiEdit');
  const show = open ?? box.hidden;
  if (show && !aiMenuReady) { renderAiMenu(document.getElementById('aiMenu')); aiMenuReady = true; }
  box.hidden = !show;
  btn.setAttribute('aria-expanded', String(show));
  btn.classList.toggle('open', show);
}

async function initSend() {
  try { sendOpts = { ...SEND, ...(await chrome.storage.local.get(SEND)) }; } catch {}
  // «Mis IAs» se despliega aquí mismo (también están en las opciones y en la bienvenida)
  document.getElementById('aiEdit').addEventListener('click', () => toggleAiMenu());
  chrome.storage.onChanged.addListener((changes, area) => {
    if (area !== 'local' || !Object.keys(SEND).some((k) => k in changes)) return;
    for (const k of Object.keys(SEND)) if (k in changes) sendOpts[k] = changes[k].newValue ?? SEND[k];
    renderSendButtons();
  });
  renderSendButtons();
}

function notFound() {
  document.getElementById('docTitle').textContent = '—';
  const p = document.createElement('p');
  p.className = 'notfound';
  p.textContent = t('notFound');
  document.getElementById('messages').appendChild(p);
}

(async () => {
  document.querySelectorAll('[data-i18n]').forEach((el) => { el.textContent = t(el.dataset.i18n); });
  document.querySelectorAll('[data-i18n-title]').forEach((el) => { el.title = t(el.dataset.i18nTitle); });
  document.title = t('printTitle');
  document.getElementById('moreLink').href = t('moreUrl');
  document.getElementById('supportLink').href = 'https://paypal.me/gofiodesign';
  renderShare(document.getElementById('shareBox'));
  renderShare(document.getElementById('shareDonate'));
  const cl = document.getElementById('creditLink');
  cl.textContent = t('extShortName');
  cl.href = t('moreUrl');
  await initOpts();
  document.getElementById('printBtn').addEventListener('click', () => window.print());
  // Desplegables de la barra («Opciones», hilos, ramas): se cierran al pulsar fuera o con Esc
  const menus = () => document.querySelectorAll('#toolbar details[open]');
  document.addEventListener('click', (e) => menus().forEach((d) => { if (!d.contains(e.target)) d.open = false; }));
  document.addEventListener('keydown', (e) => {
    if (e.key !== 'Escape') return;
    menus().forEach((d) => { d.open = false; if (d.contains(document.activeElement)) d.querySelector('summary').focus(); });
  });
  initMarkdown();
  await initSend();

  const id = new URLSearchParams(location.search).get('id');
  try {
    const key = `doc_${id}`;
    const stored = await chrome.storage.session.get(key);
    const data = stored[key];
    if (!data) { notFound(); return; }
    render(data);
    try { await maybeAsk(); } catch (err) { console.warn(err); }
    // Limpieza: borrar documentos de más de 6 horas (los datos de sesión
    // desaparecen de todas formas al cerrar Chrome).
    const all = await chrome.storage.session.get(null);
    const old = Object.keys(all).filter((k) => k.startsWith('doc_') && k !== key &&
      Date.now() - Number(k.slice(4).split('-')[0]) > 6 * 3600 * 1000);
    if (old.length) await chrome.storage.session.remove(old);
  } catch (err) {
    console.error(err);
    notFound();
  }
})();
