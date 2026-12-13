// «Mis IAs»: las IAs a las que se puede pasar un chat. Lo usan la página de
// opciones y la bienvenida. Al marcar una se pide permiso solo para su web
// (opcional); al desmarcarla se retira si ninguna otra marcada lo necesita.
'use strict';
const AI_MENU_DEFAULTS = { aiTargets: [], reuseTab: true, handoff: true };

async function renderAiMenu(box) {
  const tr = (k) => chrome.i18n.getMessage(k) || k;
  let o = { ...AI_MENU_DEFAULTS };
  try { o = { ...o, ...(await chrome.storage.local.get(AI_MENU_DEFAULTS)) }; } catch {}
  const save = () => chrome.storage.local.set(o).catch(() => {});
  const el = (tag, cls, text) => { const n = document.createElement(tag); if (cls) n.className = cls; if (text) n.textContent = text; return n; };
  const check = (label, checked, onChange) => {
    const l = el('label', 'ai-check');
    const cb = document.createElement('input');
    cb.type = 'checkbox';
    cb.checked = checked;
    cb.addEventListener('change', () => onChange(cb));
    l.append(cb, el('span', '', label));
    return l;
  };

  box.replaceChildren();
  box.classList.add('ai-menu');
  const lists = { ai: el('div', 'ai-grid'), mode: el('div', 'ai-grid') };
  // Chrome deja resaltado «Denegar» en su diálogo: avisamos antes de que salga
  const note = el('p', 'ai-perm', tr('permNote'));
  for (const tg of AI_TARGETS) {
    lists[tg.mode ? 'mode' : 'ai'].appendChild(check(tg.name, o.aiTargets.includes(tg.id), async (cb) => {
      if (cb.checked) {
        // Si se rechaza el permiso sigue valiendo: queda el Ctrl+V
        note.classList.add('flash');
        try { await chrome.permissions.request({ origins: tg.origins }); } catch (err) { console.warn(err); }
        note.classList.remove('flash');
        o.aiTargets = [...new Set([...o.aiTargets, tg.id])];
      } else {
        o.aiTargets = o.aiTargets.filter((x) => x !== tg.id);
        const still = AI_TARGETS.filter((x) => o.aiTargets.includes(x.id)).flatMap((x) => x.origins);
        const drop = tg.origins.filter((x) => !still.includes(x));
        if (drop.length) try { await chrome.permissions.remove({ origins: drop }); } catch (err) { console.warn(err); }
      }
      await save();
    }));
  }
  box.append(note, lists.ai, el('p', 'ai-group', tr('otherMode')), lists.mode, el('hr'));
  for (const [key, label] of [['reuseTab', 'reuseTab'], ['handoff', 'addHandoff']]) {
    box.appendChild(check(tr(label), o[key], async (cb) => { o[key] = cb.checked; await save(); }));
  }
}
