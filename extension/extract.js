// Chats de IA → Vista limpia + PDF — extractor
// Se inyecta en la pestaña al pulsar el icono. El valor final (una promesa)
// es lo que recibe el service worker.
(async () => {
  'use strict';

  // ---------------------------------------------------------------------------
  // Imágenes dentro del documento. Las de ChatGPT (y otras webs) solo se ven con
  // la sesión de la página: la vista de impresión no las puede cargar. Se leen
  // aquí, con la sesión, y viajan como data: (reducidas si son grandes), así
  // salen en el PDF y van como archivos en el .zip. Si alguna no se puede leer,
  // queda su dirección.
  // ---------------------------------------------------------------------------
  const IMG_BUDGET = 6 * 1024 * 1024;   // chrome.storage.session admite 10 MB en total
  const IMG_MAX_SIDE = 2000;
  let imgUsed = 0;

  // Una imagen como data: (para las ramas, que llegan como texto de la API)
  async function imageData(src) {
    const blob = src && await fetchImage(src);
    if (!blob) return null;
    const data = await toDataURL(await shrink(blob));
    if (!data || !/^data:image\/(png|jpe?g|gif|webp);/i.test(data) || imgUsed + data.length > IMG_BUDGET) return null;
    imgUsed += data.length;
    return data;
  }

  async function fetchImage(src) {
    const tryFetch = async (init) => {
      const ctl = new AbortController();
      const timer = setTimeout(() => ctl.abort(), 10000);
      try {
        const r = await fetch(src, { ...init, signal: ctl.signal });
        if (!r.ok) return null;
        const b = await r.blob();
        return /^image\//.test(b.type) ? b : null;
      } catch { return null; } finally { clearTimeout(timer); }
    };
    return (await tryFetch({ credentials: 'include' })) || (await tryFetch({ credentials: 'omit' }));
  }

  async function shrink(blob) {
    if (blob.type === 'image/gif' || blob.type === 'image/svg+xml') return blob;
    try {
      const bmp = await createImageBitmap(blob);
      const k = Math.min(1, IMG_MAX_SIDE / Math.max(bmp.width, bmp.height));
      if (k === 1 && blob.size < 700 * 1024) { bmp.close(); return blob; }
      const c = new OffscreenCanvas(Math.round(bmp.width * k), Math.round(bmp.height * k));
      c.getContext('2d').drawImage(bmp, 0, 0, c.width, c.height);
      bmp.close();
      const out = await c.convertToBlob({ type: 'image/webp', quality: 0.85 });
      return out.size < blob.size ? out : blob;
    } catch { return blob; }
  }

  const toDataURL = (blob) => new Promise((ok) => {
    const fr = new FileReader();
    fr.onload = () => ok(fr.result);
    fr.onerror = () => ok(null);
    fr.readAsDataURL(blob);
  });

  async function inlineImages(res) {
    const msgs = (res?.messages || []).filter((m) => m.html && /<img/i.test(m.html));
    if (!msgs.length) return res;
    const tpls = msgs.map((m) => { const t = document.createElement('template'); t.innerHTML = m.html; return t; });
    const srcs = [...new Set(tpls.flatMap((t) => [...t.content.querySelectorAll('img')].map((i) => i.getAttribute('src'))))]
      .filter((s) => s && /^(https?|blob):/i.test(s));
    if (!srcs.length) return res;
    const map = new Map();
    const queue = [...srcs];
    const worker = async () => {
      while (queue.length) {
        const src = queue.shift();
        const blob = await fetchImage(src);
        if (!blob) continue;
        const data = await toDataURL(await shrink(blob));
        if (!data || !/^data:image\/(png|jpe?g|gif|webp);/i.test(data) || imgUsed + data.length > IMG_BUDGET) continue;
        imgUsed += data.length;
        map.set(src, data);
      }
    };
    await Promise.all([worker(), worker(), worker(), worker()]);
    if (!map.size) return res;
    msgs.forEach((m, i) => {
      let changed = false;
      tpls[i].content.querySelectorAll('img').forEach((img) => {
        const d = map.get(img.getAttribute('src'));
        if (!d) return;
        img.setAttribute('data-orig', img.getAttribute('src'));
        img.setAttribute('src', d);
        changed = true;
      });
      if (changed) m.html = tpls[i].innerHTML;
    });
    return res;
  }

  return inlineImages(await (async () => {

  const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
  const host = location.hostname.replace(/^www\./, '');

  // Segunda pasada (frames.js marca el modo): solo los marcos donde Claude
  // pinta sus artefactos (*.claudeusercontent.com); el resto no hace nada.
  const framesOnly = !!globalThis.__aiPdfFramesOnly;
  delete globalThis.__aiPdfFramesOnly;
  const ARTIFACT_HOST = /(^|\.)claudeusercontent\.com$/;
  // Los documentos about:srcdoc (las «mesas de trabajo» de un diseño) no tienen
  // host propio: cuenta el origen que heredan.
  const hostOf = (o) => { try { return new URL(o).hostname; } catch { return ''; } };
  const inArtifact = (w) => ARTIFACT_HOST.test(w.location.hostname) || ARTIFACT_HOST.test(hostOf(w.origin));
  if (framesOnly) {
    if (!inArtifact(window)) return null;
    // Si el marco padre es del mismo artefacto, ya lo lee él (ver artboards)
    try { if (window.parent !== window && inArtifact(window.parent)) return null; } catch {}
  }

  // ---------------------------------------------------------------------------
  // Adaptadores por sitio. `items` devuelve los nodos de mensaje en orden;
  // `role` dice si es del usuario o de la IA; `content` elige el nodo a copiar.
  // ---------------------------------------------------------------------------
  const ADAPTERS = [
    {
      name: 'ChatGPT',
      match: /(^|\.)chatgpt\.com$|(^|\.)chat\.openai\.com$/,
      selector: '[data-user-message-bubble], [data-response-body], [data-message-author-role]',
      role: (el) =>
        el.matches('[data-user-message-bubble], [data-message-author-role="user"]') ? 'user' : 'assistant',
      // Los turnos antiguos llegan con retraso al subir (modo Work, conversaciones largas)
      settle: 4000,
      branches: () => chatgptBranches(),
      title: (t) => t.replace(/\s*[-|–]\s*ChatGPT\s*$/i, '').replace(/^ChatGPT\s*[-|–]\s*/i, '')
    },
    {
      name: 'Claude',
      match: /(^|\.)claude\.ai$/,
      selector: '[data-testid="user-message"], [data-testid="assistant-message"], .font-claude-message, .font-claude-response',
      role: (el) => (el.matches('[data-testid="user-message"]') ? 'user' : 'assistant'),
      artifacts: () => claudeArtifacts(),
      branches: () => claudeBranches(),
      title: (t) => t.replace(/\s*[-|–]\s*Claude\s*$/i, '')
    },
    {
      name: 'Gemini',
      match: /(^|\.)gemini\.google\.com$/,
      selector: 'user-query, model-response',
      role: (el) => (el.tagName === 'USER-QUERY' ? 'user' : 'assistant'),
      content: (el) =>
        el.tagName === 'USER-QUERY'
          ? el.querySelector('.query-text') || el
          : el.querySelector('message-content') || el,
      title: (t) => t.replace(/\s*[-|–]\s*(Google\s+)?Gemini\s*$/i, '')
    },
    {
      // copilot.microsoft.com redirige a copilot.com, que manda al chat de
      // copilot.cloud.microsoft (o m365.cloud.microsoft/chat con cuenta de trabajo).
      // Interfaz nueva: componentes «fai-» de Fluent; la lista es virtual.
      name: 'Copilot',
      match: /(^|\.)copilot\.(microsoft\.com|com|cloud\.microsoft)$|(^|\.)m365\.cloud\.microsoft$/,
      selector: '.fai-UserMessage__message, [data-testid="markdown-reply"], ' +
        '[data-content="user-message"], [data-content="ai-message"]',
      role: (el) =>
        el.matches('.fai-UserMessage__message, [data-content="user-message"]') ? 'user' : 'assistant',
      // La lista reutiliza nodos al hacer scroll y a veces un mensaje enseña un
      // instante el texto de otro: clave por elemento de la lista y gana la
      // última lectura.
      // Las conversaciones largas pasan de 70 000 px: en vez de bajar media
      // pantalla cada vez, se salta hasta el final del último elemento montado
      // (ya leído); así la lista monta los siguientes.
      step: (scroller) => {
        const last = [...document.querySelectorAll('[data-virtualizer-key]')].pop();
        return last ? last.getBoundingClientRect().bottom - scroller.getBoundingClientRect().top - scroller.clientHeight : 0;
      },
      key: (el, role) => {
        const item = el.closest('[data-virtualizer-key]')?.getAttribute('data-virtualizer-key');
        return item && `${item}|${role}`;
      },
      // …y la respuesta puede pintarse después que la pregunta siguiente: se
      // ordena por la posición en la lista
      order: (el, role) => {
        const i = el.closest('[data-virtualizer-index]')?.getAttribute('data-virtualizer-index');
        return i == null ? null : Number(i) * 2 + (role === 'user' ? 0 : 1);
      },
      title: (t) => t.replace(/\s*[-|–]\s*(Microsoft\s+)?(365\s+)?Copilot(\s+Chat)?\s*$/i, '')
    },
    {
      name: 'Perplexity',
      match: /(^|\.)perplexity\.ai$/,
      selector: '[data-message-bubble], [class*="group/query"], h1[class*="query"], [id^="markdown-content"], .prose',
      role: (el) => (el.matches('[data-message-bubble], [class*="group/query"], h1') ? 'user' : 'assistant')
    },
    {
      name: 'DeepSeek',
      match: /(^|\.)chat\.deepseek\.com$/,
      selector: '.ds-message, .ds-markdown',
      role: (el) => (el.querySelector('.ds-markdown') || el.matches('.ds-markdown') ? 'assistant' : 'user')
    },
    {
      name: 'Grok',
      match: /(^|\.)grok\.com$|(^|\.)x\.com$/,
      selector: '.message-bubble',
      role: (el) => (el.closest('[class*="items-end"]') ? 'user' : 'assistant')
    },
    {
      name: 'Le Chat',
      match: /(^|\.)chat\.mistral\.ai$/,
      selector: '[data-message-author-role], [data-message-part-type="answer"]',
      role: (el) => (el.getAttribute('data-message-author-role') === 'user' ? 'user' : 'assistant')
    },
    {
      // Cualquier web que use el atributo estándar de muchas interfaces de chat
      name: 'Chat',
      match: () => !!document.querySelector('[data-message-author-role]'),
      selector: '[data-message-author-role]',
      role: (el) => (el.getAttribute('data-message-author-role') === 'user' ? 'user' : 'assistant')
    }
  ];

  const adapter = ADAPTERS.find((a) =>
    typeof a.match === 'function' ? a.match() : a.match.test(host)
  );

  // ---------------------------------------------------------------------------
  // Limpieza de un nodo: quita la interfaz, conserva texto, código, fórmulas,
  // tablas, imágenes y enlaces.
  // ---------------------------------------------------------------------------
  const REMOVE = [
    'script', 'style', 'noscript', 'template', 'iframe', 'object', 'embed',
    'button', 'textarea', 'input', 'select', 'form', 'nav', 'dialog',
    '[role="button"]:not(:has(p, pre, table, img))',
    '.sr-only', '[data-markdown-copy="exclude"]', 'h3.sr-only', 'h4[data-conversation-role]',
    '[data-testid*="action"]', '[data-testid*="copy"]', '[data-testid*="feedback"]',
    '[class*="copy-button"]', '[aria-label*="Copy" i]', '[aria-label*="Copiar" i]',
    // Copias de la cabecera de una tabla que se quedan fijas al hacer scroll (Perplexity)
    '[aria-hidden="true"]:has(table)',
    'message-actions', 'mat-icon', '.cdk-visually-hidden', 'source-footnote', 'sources-carousel'
  ].join(',');

  // Bloques de código: <pre>, y también los de ChatGPT que ya no usan <pre>
  // (div[data-code-block] > cabecera + div[data-code-block-source] > code)
  const CODE_BOX = 'pre, [data-code-block]:not(:has(pre)) [data-code-block-source]';

  function codeText(pre) {
    const lines = pre.querySelectorAll('.cm-line');
    if (lines.length) return [...lines].map((l) => l.textContent).join('\n');
    const code = pre.querySelector('code') || pre;
    const txt = code.innerText || code.textContent || '';
    return txt.replace(/\n$/, '');
  }

  function codeLang(pre) {
    const withClass = [pre, pre.querySelector('code'), pre.parentElement].find(
      (n) => n && /(?:^|\s)(?:language|lang)-([\w+#-]+)/.test(n.className || '')
    );
    if (withClass) return withClass.className.match(/(?:^|\s)(?:language|lang)-([\w+#-]+)/)[1];
    const dl = (pre.closest('[data-language]') || pre.querySelector('[data-language]'))?.getAttribute('data-language');
    if (dl) return dl === 'plaintext' ? 'text' : dl;
    // ChatGPT: el nombre va en la cabecera del bloque, varios niveles por encima
    const head = [...(pre.closest('[data-code-block]')?.children || [])].find((n) => !n.contains(pre));
    const name = head?.textContent.trim() || '';
    if (/^[A-Za-z][\w+#.-]{0,15}$/.test(name)) return name.toLowerCase();
    // Cabecera con el nombre del lenguaje (ChatGPT, Claude, Gemini…)
    let box = pre.parentElement;
    for (let i = 0; i < 4 && box; i++, box = box.parentElement) {
      const label = [...box.querySelectorAll('span, div')].find(
        (n) => n.childElementCount === 0 && !pre.contains(n) &&
          /^[A-Za-z][\w+#.-]{0,15}$/.test(n.textContent.trim())
      );
      if (label) return label.textContent.trim().toLowerCase();
    }
    return '';
  }

  function cleanNode(source) {
    // Datos que hay que leer del nodo original (renderizado) antes de clonar
    const origPres = [...source.querySelectorAll(CODE_BOX)];
    const codes = origPres.map((p) => ({ text: codeText(p), lang: codeLang(p) }));
    const origImgs = [...source.querySelectorAll('img')];
    const imgs = origImgs.map((img) => ({
      src: img.currentSrc || img.src,
      small: (img.naturalWidth && img.naturalWidth < 28) || (img.width && img.width < 28)
    }));

    const node = source.cloneNode(true);

    // Código: sustituir por un <pre><code> limpio
    [...node.querySelectorAll(CODE_BOX)].forEach((pre, i) => {
      const info = codes[i];
      if (!info) return;
      const clean = document.createElement('pre');
      const code = document.createElement('code');
      if (info.lang) clean.setAttribute('data-lang', info.lang);
      code.textContent = info.text;
      clean.appendChild(code);
      // Si el <pre> está dentro de una caja con cabecera/botones, reemplazar la caja
      let target = pre;
      const box = pre.parentElement;
      const block = pre.closest('[data-code-block]');
      if (block && block !== node && node.contains(block)) target = block;
      else if (box && box !== node && box.querySelectorAll(CODE_BOX).length === 1 &&
          box.textContent.trim().length - pre.textContent.trim().length < 40) {
        target = box;
        const box2 = box.parentElement;
        if (box2 && box2 !== node && box2.querySelectorAll(CODE_BOX).length === 1 &&
            box2.textContent.trim().length - pre.textContent.trim().length < 40) target = box2;
      }
      target.replaceWith(clean);
    });

    // Imágenes: rutas absolutas, quitar iconos
    [...node.querySelectorAll('img')].forEach((img, i) => {
      const info = imgs[i];
      if (!info || info.small || !info.src || info.src.startsWith('data:image/svg')) { img.remove(); return; }
      img.setAttribute('src', info.src);
      img.removeAttribute('srcset');
    });

    // Fórmulas KaTeX/MathJax: quedarse con el MathML que Chrome sabe pintar
    node.querySelectorAll('.katex').forEach((k) => {
      const math = k.querySelector('.katex-mathml math, math');
      if (math) {
        const block = !!k.closest('.katex-display');
        if (block) math.setAttribute('display', 'block');
        (k.closest('.katex-display') || k).replaceWith(math);
      }
    });
    node.querySelectorAll('mjx-container').forEach((m) => {
      const math = m.querySelector('mjx-assistive-mml math');
      if (math) m.replaceWith(math);
    });

    node.querySelectorAll(REMOVE).forEach((n) => n.remove());
    node.querySelectorAll('svg').forEach((n) => n.remove());

    // Enlaces absolutos
    node.querySelectorAll('a[href]').forEach((a) => {
      try { a.setAttribute('href', new URL(a.getAttribute('href'), location.href).href); } catch {}
    });

    return node.innerHTML.trim();
  }

  // ---------------------------------------------------------------------------
  // Recorrido de la conversación (algunas webs cargan mensajes al hacer scroll)
  // ---------------------------------------------------------------------------
  function scrollParent(el) {
    for (let n = el?.parentElement; n && n !== document.documentElement; n = n.parentElement) {
      const s = getComputedStyle(n);
      if (/(auto|scroll)/.test(s.overflowY) && n.scrollHeight > n.clientHeight + 10) return n;
    }
    return document.scrollingElement;
  }

  // Lo que no se pinta (display:none…) no cuenta: ChatGPT deja montada, oculta,
  // la conversación anterior al cambiar entre Chat, Work y Codex.
  const rendered = (el) => el.checkVisibility?.() !== false;

  function currentItems() {
    const all = [...document.querySelectorAll(adapter.selector)].filter(rendered);
    // quitar coincidencias anidadas
    return all.filter((el) => !all.some((o) => o !== el && o.contains(el)));
  }

  // Texto del mensaje sin la interfaz que cleanNode va a quitar (botones que
  // salen al pasar el ratón, la cabecera fija de una tabla que solo existe
  // mientras la tabla está a la vista…). Si no, el mismo mensaje cambia de
  // texto durante el scroll y sale repetido (Perplexity).
  function keyText(src) {
    const ui = new Set(src.querySelectorAll(REMOVE));
    if (!ui.size) return (src.textContent || '').trim();
    const walker = document.createTreeWalker(src, NodeFilter.SHOW_ELEMENT | NodeFilter.SHOW_TEXT, {
      acceptNode: (n) => (ui.has(n) ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT)
    });
    let text = '';
    for (let n = walker.nextNode(); n; n = walker.nextNode()) if (n.nodeType === 3) text += n.data;
    return text.trim();
  }

  function keyFor(el, role, text) {
    const turn = el.closest('[data-turn-key]')?.getAttribute('data-turn-key') ||
      el.closest('[data-message-id]')?.getAttribute('data-message-id') || '';
    let h = 0;
    for (let i = 0; i < Math.min(text.length, 400); i++) h = (h * 31 + text.charCodeAt(i)) | 0;
    return `${turn}|${role}|${text.length}|${h}`;
  }

  async function collect() {
    const first = currentItems()[0];
    if (!first) return [];
    const scroller = scrollParent(first);
    const startTop = scroller.scrollTop;

    // 1. Subir hasta arriba para que carguen los mensajes antiguos, hasta que
    // nada cambie durante `settle` ms (ChatGPT tarda más de 2 s en cargar
    // los primeros turnos)
    const settle = adapter.settle || 1200;
    let last = '', quiet = 0;
    for (let i = 0; i < 60 && quiet < settle; i++) {
      scroller.scrollTop = 0;
      await sleep(500);
      const now = `${scroller.scrollHeight}|${currentItems().length}`;
      quiet = now === last ? quiet + 500 : 0;
      last = now;
    }

    // 2. Bajar por tramos recogiendo los mensajes (por si se desmontan)
    const seen = new Map();
    const grab = () => {
      for (const el of currentItems()) {
        const role = adapter.role(el);
        const src = adapter.content ? adapter.content(el) : el;
        const text = keyText(src);
        if (!text && !src.querySelector('img')) continue;
        const own = adapter.key?.(el, role);
        const key = own || keyFor(el, role, text);
        if (own || !seen.has(key)) seen.set(key, { role, html: cleanNode(src), pos: adapter.order?.(el, role) });
      }
    };
    const step = Math.max(300, scroller.clientHeight * 0.8);
    for (let i = 0; i < 400; i++) {
      grab();
      if (scroller.scrollTop + scroller.clientHeight >= scroller.scrollHeight - 5) break;
      scroller.scrollTop += Math.max(step, adapter.step?.(scroller) || 0);
      await sleep(250);
    }
    grab();

    scroller.scrollTop = startTop;
    const out = [...seen.values()].filter((m) => m.html);
    if (out.every((m) => Number.isFinite(m.pos))) out.sort((a, b) => a.pos - b.pos);
    return out.map(({ role, html }) => ({ role, html }));
  }

  // ---------------------------------------------------------------------------
  // Artefactos de Claude. Se pintan en un panel aparte (a menudo en un iframe de
  // otro dominio al que la extensión no puede entrar), así que se leen de los
  // datos de la conversación que la propia web de claude.ai ya carga, con la
  // sesión del usuario y sin salir de claude.ai. Devuelve, por cada respuesta
  // de Claude en la rama visible, los artefactos que creó o cambió, en el
  // estado que tenían tras esa respuesta.
  // ---------------------------------------------------------------------------
  const EXT_LANG = {
    js: 'javascript', mjs: 'javascript', jsx: 'jsx', ts: 'typescript', tsx: 'tsx', py: 'python', rb: 'ruby',
    sh: 'bash', ps1: 'powershell', yml: 'yaml', md: 'markdown', htm: 'html', rs: 'rust', kt: 'kotlin', cs: 'csharp'
  };
  const TEXT_EXT = /\.(md|markdown|txt|html?|svg|css|s?js|mjs|jsx|tsx?|json|ya?ml|xml|csv|tsv|py|rb|php|java|kt|go|rs|c|cc|cpp|h|hpp|cs|swift|sh|bash|ps1|sql|toml|ini|tex|r|lua|dart|vue|mermaid|mmd)$/i;

  function artifactKind(type, lang, name) {
    const ext = (name.match(/\.([\w]+)$/) || [])[1]?.toLowerCase() || '';
    if (type === 'text/markdown' || /^(md|markdown|txt)$/.test(ext)) return { kind: 'markdown' };
    if (type === 'image/svg+xml' || ext === 'svg') return { kind: 'svg' };
    if (type === 'text/html' || /^html?$/.test(ext)) return { kind: 'html' };
    if (type === 'application/vnd.ant.react') return { kind: 'code', lang: 'jsx' };
    if (type === 'application/vnd.ant.mermaid' || /^(mermaid|mmd)$/.test(ext)) return { kind: 'code', lang: 'mermaid' };
    return { kind: 'code', lang: lang || EXT_LANG[ext] || ext };
  }

  // ---------------------------------------------------------------------------
  // Ramas («hilos»): al editar un mensaje o regenerar una respuesta, la web solo
  // pinta la rama elegida; las demás se leen del árbol de la conversación en su
  // API, con la sesión. Cada rama va desde donde se separa hasta su final.
  // nodes: Map id → { id, parent, role: 'user'|'assistant'|null, md, images }
  // ---------------------------------------------------------------------------
  const MAX_BRANCHES = 20;

  function branchesOf(nodes, leafId) {
    const kids = new Map();
    for (const n of nodes.values()) {
      if (!kids.has(n.parent)) kids.set(n.parent, []);
      kids.get(n.parent).push(n.id);
    }
    const pathTo = (id) => {
      const out = [];
      for (let n = nodes.get(id); n && out.length <= nodes.size; n = nodes.get(n.parent)) out.unshift(n);
      return out;
    };
    const shown = (n) => n.role && (n.md.trim() || n.images.length);
    const main = pathTo(leafId);
    const onMain = new Set(main.map((n) => n.id));
    const leaves = [...nodes.values()].filter((n) => !kids.has(n.id) && !onMain.has(n.id));
    const out = [];
    for (const leaf of leaves) {
      const path = pathTo(leaf.id);
      const fork = path.findIndex((n) => !onMain.has(n.id));
      if (fork < 0) continue;
      const messages = path.slice(fork).filter(shown).map((n) => ({ role: n.role, md: n.md, images: n.images }));
      if (!messages.length) continue;
      out.push({ from: main.slice(0, fork).filter(shown).length + 1, messages });
    }
    out.sort((a, b) => a.from - b.from);
    return out.slice(0, MAX_BRANCHES);
  }

  // Imágenes de las ramas: en data:, dentro del Markdown
  async function withImages(branches, resolve) {
    for (const b of branches) {
      for (const m of b.messages) {
        const imgs = [];
        for (const ref of m.images) { const d = await imageData(await resolve(ref)); if (d) imgs.push(d); }
        delete m.images;
        if (imgs.length) m.md = `${imgs.map((d) => `![](${d})`).join('\n\n')}\n\n${m.md}`.trim();
      }
    }
    return branches;
  }

  let claudeData = null;
  function claudeConversation() {
    if (claudeData) return claudeData;
    claudeData = (async () => {
      const conv = location.pathname.match(/\/chat\/([0-9a-f-]{36})/i)?.[1];
      if (!conv) return null;
      const getJSON = async (url) => {
        const r = await fetch(url, { credentials: 'include', headers: { accept: 'application/json' } });
        if (!r.ok) throw new Error(`${r.status} ${url}`);
        return r.json();
      };
      let org = decodeURIComponent(document.cookie.match(/(?:^|;\s*)lastActiveOrg=([^;]+)/)?.[1] || '');
      if (!org) org = (await getJSON('/api/organizations'))?.[0]?.uuid;
      if (!org) return null;
      return getJSON(`/api/organizations/${org}/chat_conversations/${conv}` +
        '?tree=True&rendering_mode=messages&render_all_tools=true');
    })();
    return claudeData;
  }

  async function claudeBranches() {
    const data = await claudeConversation();
    const all = data?.chat_messages || [];
    if (!all.length) return null;
    const nodes = new Map(all.map((m) => [m.uuid, {
      id: m.uuid,
      parent: m.parent_message_uuid,
      role: m.sender === 'human' ? 'user' : m.sender === 'assistant' ? 'assistant' : null,
      md: (m.content || []).filter((b) => b?.type === 'text' && b.text).map((b) => b.text).join('\n\n') || m.text || '',
      images: (m.files_v2 || m.files || []).filter((f) => f?.file_kind === 'image' || /^image\//.test(f?.file_type || ''))
        .map((f) => f.preview_url || f.thumbnail_url).filter(Boolean)
    }]));
    return withImages(branchesOf(nodes, data.current_leaf_message_uuid), (u) => u);
  }

  async function chatgptBranches() {
    const conv = location.pathname.match(/\/c\/([0-9a-f-]{36})/i)?.[1];
    if (!conv) return null;
    const session = await (await fetch('/api/auth/session', { credentials: 'include' })).json();
    const token = session?.accessToken;
    if (!token) return null;
    const api = async (url) => {
      const r = await fetch(url, { credentials: 'include', headers: { authorization: `Bearer ${token}`, accept: 'application/json' } });
      if (!r.ok) throw new Error(`${r.status} ${url}`);
      return r.json();
    };
    const data = await api(`/backend-api/conversation/${conv}`);
    const nodes = new Map();
    for (const [id, n] of Object.entries(data.mapping || {})) {
      const msg = n.message;
      const role = msg?.author?.role;
      const ct = msg?.content?.content_type;
      const visible = (role === 'user' || role === 'assistant') && (msg.recipient || 'all') === 'all' &&
        !msg.metadata?.is_visually_hidden_from_conversation && (ct === 'text' || ct === 'multimodal_text');
      const parts = visible ? msg.content.parts || [] : [];
      nodes.set(id, {
        id,
        parent: n.parent,
        role: visible ? role : null,
        // Las citas de ChatGPT van entre caracteres privados (\ue200…\ue201)
        md: parts.filter((p) => typeof p === 'string').join('\n\n').replace(/\ue200[^\ue201]*\ue201/g, '').trim(),
        images: parts.filter((p) => p?.content_type === 'image_asset_pointer' && p.asset_pointer).map((p) => p.asset_pointer)
      });
    }
    const resolve = async (pointer) => {
      const id = pointer.replace(/^[a-z-]+:\/\//, '');
      for (const url of [`/backend-api/files/download/${id}?conversation_id=${conv}&inline=false`, `/backend-api/files/${id}/download`]) {
        try { const j = await api(url); if (j?.download_url) return j.download_url; } catch {}
      }
      return null;
    };
    return withImages(branchesOf(nodes, data.current_node), resolve);
  }

  // ---------------------------------------------------------------------------
  // Proyectos de Claude Code (claude.ai/code/project/chan_…): el chat del
  // proyecto y sus hilos. La página solo monta unas filas a la vez y los hilos
  // se abren de uno en uno: se leen de la API de la propia web, con la sesión.
  // timeline = chat del proyecto (lo más nuevo primero, por páginas);
  // threads/<id> = un hilo entero, del más antiguo al más nuevo. Texto en Markdown.
  // ---------------------------------------------------------------------------
  async function claudeCodeProject() {
    const chan = location.pathname.match(/\/code\/project\/(chan_[A-Za-z0-9]+)/)?.[1];
    if (!chan) return null;
    const base = `/v1/code/channels/${encodeURIComponent(chan)}`;
    const api = async (p) => {
      const r = await fetch(base + p, { credentials: 'include', headers: { 'anthropic-version': '2023-06-01', accept: 'application/json' } });
      if (!r.ok) throw new Error(`${r.status} ${p}`);
      return r.json();
    };
    const toMsg = (x) => {
      let md = (x.body || '').trim();
      for (const a of x.attachments || []) md += `\n\n*[${a.filename || 'archivo'}]*`;
      for (const o of x.attached_outputs || []) {
        md += /^https:/.test(o.href || '') ? `\n\n[${o.filename || o.path || 'archivo'}](${o.href})` : `\n\n*[${o.filename || o.path || 'archivo'}]*`;
      }
      md = md.trim();
      return md && { role: x.author_account_id ? 'user' : 'assistant', md };
    };
    const info = await api('').catch(() => null);
    const items = [];
    let cursor = '';
    for (let i = 0; i < 50; i++) {
      const page = await api(`/timeline?limit=100${cursor ? `&cursor=${encodeURIComponent(cursor)}` : ''}`);
      items.push(...(page.data || []));
      cursor = page.next_cursor;
      if (!cursor || !page.data?.length) break;
    }
    items.sort((a, b) => String(a.created_at).localeCompare(String(b.created_at)));
    const messages = items.map(toMsg).filter(Boolean);
    const threads = [];
    for (const root of items.filter((x) => x.has_thread)) {
      try {
        const th = await api(`/threads/${encodeURIComponent(root.id)}`);
        const msgs = (th.data || []).map(toMsg).filter(Boolean);
        if (msgs.length < 2) continue;   // solo la pregunta: no hay hilo que contar
        const first = (root.body || '').replace(/\s+/g, ' ').trim();
        threads.push({ title: first.length > 90 ? `${first.slice(0, 88)}…` : first || '—', messages: msgs });
      } catch (err) {
        console.warn('[IA → PDF · MD · IA] hilo', err);
      }
    }
    return { title: info?.channel?.name || document.title.replace(/\s*[-|–]\s*Claude Code\s*$/i, ''), messages, threads };
  }

  async function claudeArtifacts() {
    const data = await claudeConversation();
    if (!data) return null;
    const all = data.chat_messages || [];
    const byId = new Map(all.map((m) => [m.uuid, m]));
    // Rama que se ve en pantalla: desde la hoja actual hacia arriba
    let chain = [];
    for (let m = byId.get(data.current_leaf_message_uuid); m && chain.length <= all.length; m = byId.get(m.parent_message_uuid)) chain.unshift(m);
    if (!chain.length) chain = [...all].sort((a, b) => (a.index ?? 0) - (b.index ?? 0));

    const files = new Map();
    const perMessage = [];
    for (const msg of chain) {
      if (msg.sender !== 'assistant') continue;
      const touched = [];
      for (const block of msg.content || []) {
        if (block?.type !== 'tool_use' || !block.input) continue;
        const inp = block.input;
        let key = null;
        if (block.name === 'artifacts' && inp.id) {
          key = `a:${inp.id}`;
          const prev = files.get(key);
          if (inp.command === 'update' && prev && typeof inp.old_str === 'string') {
            prev.content = prev.content.replace(inp.old_str, () => inp.new_str ?? '');
            if (inp.title) prev.title = inp.title;
          } else if (typeof inp.content === 'string') {
            const type = inp.type || prev?.type || '';
            const title = inp.title || prev?.title || inp.id;
            files.set(key, { title, type, ...artifactKind(type, inp.language || prev?.lang, title), content: inp.content });
          } else key = null;
        } else if (/^(create_file|str_replace)$/.test(block.name) && typeof inp.path === 'string' &&
                   /\/outputs\//.test(inp.path) && TEXT_EXT.test(inp.path)) {
          // Archivos que Claude entrega al usuario (/mnt/user-data/outputs/…)
          key = `f:${inp.path}`;
          const title = inp.path.split('/').pop();
          const prev = files.get(key);
          const text = inp.file_text ?? inp.content;
          if (block.name === 'create_file' && typeof text === 'string') {
            files.set(key, { title, type: '', ...artifactKind('', '', title), content: text });
          } else if (block.name === 'str_replace' && prev && typeof inp.old_str === 'string') {
            prev.content = prev.content.replace(inp.old_str, () => inp.new_str ?? '');
          } else key = null;
        }
        if (key && !touched.includes(key)) touched.push(key);
      }
      perMessage.push(touched.map((k) => {
        const f = files.get(k);
        return { title: f.title, kind: f.kind, lang: f.lang || '', content: f.content };
      }));
    }
    return perMessage;
  }

  // Marcos visibles con un artefacto de Claude (también dentro del panel, que es
  // un iframe de claude.ai). Su contenido es de otro dominio: se lee aparte.
  function artifactFrameCount(doc = document, depth = 0) {
    let n = 0;
    for (const f of doc.querySelectorAll('iframe')) {
      const r = f.getBoundingClientRect();
      if (r.width < 150 || r.height < 100) continue;
      let h = '';
      try { h = new URL(f.src, location.href).hostname; } catch {}
      if (ARTIFACT_HOST.test(h)) n++;
      else if (depth < 2) { try { if (f.contentDocument) n += artifactFrameCount(f.contentDocument, depth + 1); } catch {} }
    }
    return n;
  }

  // ---------------------------------------------------------------------------
  // Modo principal
  // ---------------------------------------------------------------------------
  const base = {
    url: location.href,
    site: adapter?.name || host,
    date: new Date().toISOString(),
    lang: document.documentElement.lang || navigator.language
  };
  if (adapter?.name === 'Claude' && !framesOnly) {
    base.artifactFrames = artifactFrameCount();
    base.artifactPage = /^\/(code\/)?artifact\//.test(location.pathname);
  }
  const rawTitle = document.title || host;

  // a) Texto seleccionado
  const sel = window.getSelection();
  if (sel && sel.rangeCount && sel.toString().trim().length > 20) {
    const wrap = document.createElement('div');
    for (let i = 0; i < sel.rangeCount; i++) wrap.appendChild(sel.getRangeAt(i).cloneContents());
    document.body.appendChild(wrap);
    wrap.style.cssText = 'position:fixed;left:-99999px;top:0;';
    const html = cleanNode(wrap);
    wrap.remove();
    return { ...base, mode: 'selection', title: rawTitle, messages: [{ role: 'content', html }] };
  }

  // b') Proyecto de Claude Code: el chat del proyecto y sus hilos
  if (adapter?.name === 'Claude' && /^\/code\/project\/chan_/.test(location.pathname)) {
    try {
      const p = await claudeCodeProject();
      if (p?.messages.length) {
        return { ...base, site: 'Claude Code', mode: 'chat', title: p.title, messages: p.messages,
          ...(p.threads.length ? { threads: p.threads } : {}) };
      }
    } catch (err) {
      console.warn('[IA → PDF · MD · IA] Claude Code', err);
    }
  }

  // b) Chat de IA reconocido
  if (adapter) {
    try {
      const messages = await collect();
      if (messages.length && adapter.artifacts) {
        try {
          const arts = await adapter.artifacts();
          if (arts && arts.some((a) => a.length)) {
            const mine = messages.filter((m) => m.role === 'assistant');
            if (mine.length === arts.length) {
              // Cada artefacto, debajo de la respuesta que lo creó o cambió
              mine.forEach((m, i) => { if (arts[i].length) m.artifacts = arts[i]; });
            } else {
              // No cuadra el recuento: la versión final de cada uno, al final
              const last = new Map();
              arts.flat().forEach((a) => { last.delete(a.title); last.set(a.title, a); });
              messages.push({ role: 'assistant', html: '', artifacts: [...last.values()] });
            }
          }
        } catch (err) {
          console.warn('[IA → PDF · MD · IA] artefactos', err);
        }
      }
      if (messages.length) {
        const title = (adapter.title ? adapter.title(rawTitle) : rawTitle).trim() || rawTitle;
        let branches;
        if (adapter.branches) {
          try { branches = await adapter.branches(); } catch (err) { console.warn('[IA → PDF · MD · IA] ramas', err); }
        }
        return { ...base, mode: 'chat', title, messages, ...(branches?.length ? { branches } : {}) };
      }
    } catch (err) {
      console.warn('[IA → PDF · MD · IA]', err);
    }
  }

  // c') Marco de un artefacto de Claude. Los diseños pintan cada página
  // («mesa de trabajo») en un iframe srcdoc del mismo origen: se copia el
  // contenido de esos iframes y se deja fuera la interfaz del lienzo.
  if (framesOnly) {
    const boards = (doc, depth = 0) => {
      const out = [];
      for (const f of doc.querySelectorAll('iframe')) {
        if (f.getAttribute('aria-hidden') === 'true') continue;
        const r = f.getBoundingClientRect();
        if (r.width < 2 || r.height < 2) continue;
        let d = null;
        try { d = f.contentDocument; } catch {}
        if (!d?.body) continue;
        const inner = depth < 3 ? boards(d, depth + 1) : [];
        if (inner.length) out.push(...inner);
        else if (d.body.innerText.trim()) out.push(d.body);
      }
      return out;
    };
    const found = boards(document);
    if (found.length) {
      // Cada página tal cual se ve (HTML ya pintado, con sus estilos y sin
      // scripts), para que la vista de impresión la muestre con su diseño
      const pages = found.map((b) => {
        const d = b.ownerDocument;
        const root = d.documentElement.cloneNode(true);
        root.querySelectorAll('script, noscript, base').forEach((n) => n.remove());
        const head = root.querySelector('head') || root.insertBefore(d.createElement('head'), root.firstChild);
        const base = d.createElement('base');
        base.href = d.baseURI;
        head.prepend(base);
        return {
          html: '<!doctype html>' + root.outerHTML,
          w: Math.max(d.documentElement.scrollWidth, 1),
          h: Math.max(d.documentElement.scrollHeight, 1)
        };
      });
      const wrap = document.createElement('div');
      for (const b of found) {
        const page = document.createElement('section');
        page.append(...[...b.childNodes].map((n) => document.importNode(n, true)));
        page.querySelectorAll('script, style, link, template, helmet').forEach((n) => n.remove());
        wrap.appendChild(page);
      }
      document.body.appendChild(wrap);
      wrap.style.cssText = 'position:fixed;left:-99999px;top:0;';
      const html = cleanNode(wrap);
      wrap.remove();
      return { ...base, mode: 'page', title: rawTitle, messages: html ? [{ role: 'content', html, boards: pages }] : [] };
    }
  }

  // c) Cualquier otra página: contenido principal
  const main = [...document.querySelectorAll('main article, article, main, [role="main"]')].find(rendered) || document.body;
  const wrap = main.cloneNode(true);
  wrap.querySelectorAll('header, footer, aside, nav, [role="navigation"], [role="banner"], [role="contentinfo"]').forEach((n) => n.remove());
  document.body.appendChild(wrap);
  wrap.style.cssText = 'position:fixed;left:-99999px;top:0;';
  const html = cleanNode(wrap);
  wrap.remove();
  return { ...base, mode: 'page', title: rawTitle, messages: html ? [{ role: 'content', html }] : [] };
})());
})();
