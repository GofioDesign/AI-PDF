// Chats de IA → Vista limpia + PDF — exportación a Markdown
// toMarkdown(doc, opts) → string. Trabaja sobre la vista ya saneada (main#doc):
// título (editado o no), línea de datos y un <section class="msg …"> por turno.
//   opts.prompts  incluir los mensajes del usuario
//   opts.labels   cabecera por turno («Tú:», «ChatGPT:»…)
//   opts.toc      índice con enlaces (el de la vista, nav.toc)
//   opts.credit   nota final (opts.creditNote, Markdown ya montado)
//   opts.image / opts.design   notas en lugar de imágenes no públicas y diseños
//   opts.asset(el)  (para el .zip) ruta del archivo de una imagen o de un diseño
//                   (.board) dentro del zip, o null si no va como archivo
'use strict';

(() => {
  const BLOCK = new Set(['p', 'div', 'section', 'article', 'figure', 'figcaption', 'details', 'summary', 'header', 'footer',
    'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'ul', 'ol', 'li', 'dl', 'dt', 'dd', 'blockquote', 'pre', 'table', 'hr', 'math']);

  // Escapar lo justo para que el texto no se convierta en formato
  // (el _ solo en los bordes de palabra: dentro de una palabra no es cursiva)
  const esc = (s) => s.replace(/([\\`*[\]<])/g, '\\$1')
    .replace(/(^|\W)_|_(?=\W|$)/g, (m) => m.replace('_', '\\_'))
    .replace(/^(\s*)([#>+-])(?=\s)/gm, '$1\\$2')
    .replace(/^(\s*\d+)\.(?=\s)/gm, '$1\\.');
  const url = (u) => u.replace(/[()\s]/g, (c) => ({ '(': '%28', ')': '%29' })[c] || encodeURIComponent(c));
  let words = { image: '[imagen]', design: '[diseño]' };
  let asset = null;

  function fence(text) {
    const runs = text.match(/`{3,}/g) || [];
    return '`'.repeat(Math.max(3, ...runs.map((r) => r.length + 1)));
  }

  function inlineCode(text) {
    const runs = text.match(/`+/g) || [];
    const ticks = '`'.repeat(Math.max(1, ...runs.map((r) => r.length + 1)));
    const pad = /^`|`$/.test(text) ? ' ' : '';
    return `${ticks}${pad}${text}${pad}${ticks}`;
  }

  function mathText(el) {
    const tex = el.querySelector('annotation[encoding="application/x-tex"]')?.textContent.trim();
    const body = tex || el.textContent.trim();
    return el.getAttribute('display') === 'block' ? `\n\n$$\n${body}\n$$\n\n` : `$${body}$`;
  }

  function image(el) {
    const alt = (el.getAttribute('alt') || '').replace(/[[\]]/g, '');
    const file = asset?.(el);
    if (file) return `![${alt}](${url(file)})`;
    // Leída con la sesión de la web (data:): enlazar su dirección original
    const src = /^data:/i.test(el.getAttribute('src') || '') && el.getAttribute('data-orig') || el.getAttribute('src') || '';
    if (!/^https?:/i.test(src)) return alt ? `${words.image.replace(/\]$/, '')}: ${alt}]` : words.image;
    return `![${alt}](${url(src)})`;
  }

  // Texto en línea de un nodo (negritas, enlaces, código…)
  function inline(node) {
    let out = '';
    for (const n of node.childNodes) {
      if (n.nodeType === Node.TEXT_NODE) { out += esc(n.data.replace(/\s+/g, ' ')); continue; }
      if (n.nodeType !== Node.ELEMENT_NODE) continue;
      const tag = n.localName;
      if (BLOCK.has(tag) && tag !== 'math') { out += ` ${blocks(n).trim().replace(/\n+/g, ' ')} `; continue; }
      const inner = () => inline(n);
      switch (tag) {
        case 'br': out += '  \n'; break;
        case 'strong': case 'b': { const s = inner().trim(); if (s) out += `**${s}**`; break; }
        case 'em': case 'i': case 'cite': { const s = inner().trim(); if (s) out += `*${s}*`; break; }
        case 's': case 'del': { const s = inner().trim(); if (s) out += `~~${s}~~`; break; }
        case 'code': case 'kbd': case 'samp': out += inlineCode(n.textContent); break;
        case 'a': {
          const href = n.getAttribute('href') || '';
          const text = inner().trim();
          if (!/^https?:/i.test(href)) out += text;
          else if (!text || text === esc(href)) out += `<${href}>`;
          else out += `[${text}](${url(href)})`;
          break;
        }
        case 'img': out += image(n); break;
        case 'math': out += mathText(n); break;
        case 'sup': out += `^${inner()}`; break;
        case 'iframe': break;
        default: out += inner();
      }
    }
    return out;
  }

  function table(el) {
    const rows = [...el.querySelectorAll('tr')].filter((r) => r.closest('table') === el);
    if (!rows.length) return '';
    const cell = (c) => inline(c).replace(/\s*\n\s*/g, ' ').trim().replace(/\|/g, '\\|') || ' ';
    const grid = rows.map((r) => [...r.children].filter((c) => /^t[dh]$/.test(c.localName)).map(cell));
    const width = Math.max(...grid.map((r) => r.length));
    const line = (r) => `| ${[...r, ...Array(width - r.length).fill(' ')].join(' | ')} |`;
    const [head, ...body] = grid;
    return [line(head), `|${' --- |'.repeat(width)}`, ...body.map(line)].join('\n');
  }

  function list(el, depth) {
    const ordered = el.localName === 'ol';
    let i = Number(el.getAttribute('start')) || 1;
    const items = [...el.children].filter((c) => c.localName === 'li');
    return items.map((li) => {
      const marker = ordered ? `${i++}.` : '-';
      const pad = ' '.repeat(marker.length + 1);
      const text = blocks(li, depth + 1).trim() || ' ';
      return `${marker} ${text.split('\n').map((l, k) => (k && l ? pad + l : l)).join('\n')}`;
    }).join('\n');
  }

  // Bloques: párrafos separados por una línea en blanco
  function blocks(node, depth = 0) {
    const parts = [];
    let buf = '';
    const flush = () => { if (buf.trim()) parts.push(buf.trim()); buf = ''; };
    for (const n of node.childNodes) {
      if (n.nodeType === Node.TEXT_NODE) { buf += esc(n.data.replace(/\s+/g, ' ')); continue; }
      if (n.nodeType !== Node.ELEMENT_NODE) continue;
      const tag = n.localName;
      if (!BLOCK.has(tag) || (tag === 'math' && n.getAttribute('display') !== 'block')) {
        const wrap = document.createElement('span');
        wrap.appendChild(n.cloneNode(true));
        buf += inline(wrap);
        continue;
      }
      flush();
      // Lista dentro de un elemento de lista: pegada a su texto
      if ((tag === 'ul' || tag === 'ol') && depth && parts.length) { parts.push(`\n${list(n, depth)}`); continue; }
      if (/^h[1-6]$/.test(tag)) parts.push(`${'#'.repeat(Math.min(6, Number(tag[1]) + 1))} ${inline(n).trim()}`);
      else if (tag === 'pre') {
        const code = (n.querySelector('code') || n).textContent.replace(/\n$/, '');
        const f = fence(code);
        parts.push(`${f}${n.getAttribute('data-lang') || ''}\n${code}\n${f}`);
      } else if (tag === 'ul' || tag === 'ol') parts.push(list(n, depth));
      else if (tag === 'blockquote') parts.push(blocks(n, depth).trim().split('\n').map((l) => `> ${l}`.trimEnd()).join('\n'));
      else if (tag === 'table') parts.push(table(n));
      else if (tag === 'hr') parts.push('---');
      else if (tag === 'math') parts.push(mathText(n).trim());
      else if (n.classList.contains('board')) {
        const file = asset?.(n);
        parts.push(file ? `[${words.design.replace(/^\[|\]$/g, '')}](${url(file)})` : words.design);
      }
      else if (n.classList.contains('artifact-title')) parts.push(`**${esc(n.textContent.trim())}**`);
      else { const s = blocks(n, depth).trim(); if (s) parts.push(s); }
    }
    flush();
    return parts.join('\n\n').replace(/\n\n\n/g, '\n');
  }

  function toMarkdown(doc, opts = {}) {
    const { prompts = true, labels = true, credit = false } = opts;
    words = { image: opts.image || '[imagen]', design: opts.design || '[diseño]' };
    asset = opts.asset || null;
    const out = [];
    const title = doc.querySelector('.doc-head h1')?.textContent.trim();
    if (title) out.push(`# ${esc(title)}`);
    const meta = doc.querySelector('.doc-head .meta');
    if (meta) out.push(`*${inline(meta).trim()}*`);
    // Índice con enlaces (si se ve en la vista): lista con enlaces a anclas <a id>
    const toc = doc.querySelector('nav.toc');
    const targets = new Set();
    if (opts.toc && toc && !toc.hidden) {
      const list = (ol, depth) => [...ol.children].flatMap((li) => {
        const a = li.querySelector(':scope > a');
        const id = a.getAttribute('href').slice(1);
        targets.add(id);
        const sub = li.querySelector(':scope > ol');
        return [`${'  '.repeat(depth)}- [${esc(a.textContent.trim())}](#${id})`, ...(sub ? list(sub, depth + 1) : [])];
      });
      const ol = toc.querySelector('ol');
      if (ol) out.push(`## ${esc(toc.querySelector('.toc-title')?.textContent.trim() || '')}`, list(ol, 0).join('\n'));
    }
    const anchor = (el) => (el.id && targets.has(el.id) ? `<a id="${el.id}"></a>\n\n` : '');
    for (const msg of doc.querySelectorAll('section.msg, .extra-title, .extra-head')) {
      // Hilos o ramas ocultos con su opción: fuera
      if (msg.closest('.extra[hidden], .extra-group[hidden]')) continue;
      if (!msg.matches('section.msg')) {
        out.push(`${anchor(msg)}${msg.matches('.extra-title') ? '##' : '###'} ${esc(msg.textContent.trim())}`);
        continue;
      }
      if (!prompts && msg.classList.contains('user')) continue;
      const body = msg.querySelector('.body');
      const text = body ? blocks(body).trim() : '';
      if (!text) continue;
      const who = msg.querySelector('.who')?.textContent.trim();
      out.push('---');
      const an = anchor(msg).trim();
      if (an) out.push(an);
      if (labels && who) out.push(`**${esc(who)}:**`);
      out.push(text);
    }
    if (credit && opts.creditNote) out.push('---', `*${opts.creditNote}*`);
    return `${out.join('\n\n').replace(/\n{3,}/g, '\n\n')}\n`;
  }

  globalThis.toMarkdown = toMarkdown;
})();
