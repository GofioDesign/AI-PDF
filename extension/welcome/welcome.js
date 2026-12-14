'use strict';
// Textos desde _locales. Los mensajes pueden llevar <strong> y <kbd>: se
// convierten a elementos de forma segura (sin innerHTML).
const t = (key) => chrome.i18n.getMessage(key) || '';

function fill(el, text) {
  el.textContent = '';
  const re = /<(strong|kbd)>(.*?)<\/\1>/g;
  let last = 0, m;
  while ((m = re.exec(text))) {
    if (m.index > last) el.append(text.slice(last, m.index));
    const tag = document.createElement(m[1]);
    tag.textContent = m[2];
    el.append(tag);
    last = re.lastIndex;
  }
  if (last < text.length) el.append(text.slice(last));
}

document.documentElement.lang = (chrome.i18n.getUILanguage() || 'es').split('-')[0];
document.title = t('extName');
document.querySelectorAll('[data-i18n]').forEach((el) => fill(el, t(el.dataset.i18n)));
document.getElementById('moreLink').href = t('moreUrl');
document.getElementById('donateLink').href = 'https://paypal.me/gofiodesign';
renderAiMenu(document.getElementById('aiMenu'));
// El corazón de «Apoya el proyecto ♥», en rojo
{
  const more = document.getElementById('moreLink');
  const [before, ...after] = more.textContent.split('♥');
  if (after.length) {
    const heart = document.createElement('span');
    heart.className = 'heart-red';
    heart.textContent = '♥';
    more.replaceChildren(before, heart, after.join('♥'));
  }
}

// ---------------------------------------------------------------------------
// Asistente: una pantalla por paso (Atrás / Siguiente) y, al finalizar, la
// pantalla de agradecimiento con la donación en grande.
// ---------------------------------------------------------------------------
{
  const steps = [...document.querySelectorAll('.steps > li')];
  const done = document.getElementById('done');
  const screens = [...steps, done];
  const back = document.getElementById('wizBack');
  const next = document.getElementById('wizNext');
  const dots = document.getElementById('wizDots');
  let cur = 0;

  steps.forEach((_, i) => {
    const d = document.createElement('button');
    d.type = 'button';
    d.className = 'dot';
    d.setAttribute('aria-label', String(i + 1));
    d.addEventListener('click', () => show(i));
    dots.appendChild(d);
  });

  function show(i, focus = true) {
    cur = Math.max(0, Math.min(screens.length - 1, i));
    screens.forEach((s, j) => {
      s.hidden = j !== cur;
      s.classList.toggle('active', j === cur);
    });
    document.body.dataset.step = cur === screens.length - 1 ? 'done' : String(cur);
    [...dots.children].forEach((d, j) => {
      d.classList.toggle('on', j === cur);
      d.classList.toggle('past', j < cur);
      d.setAttribute('aria-current', j === cur ? 'step' : 'false');
    });
    back.style.visibility = cur === 0 ? 'hidden' : '';
    const last = cur === steps.length - 1;
    next.textContent = t(last ? 'navFinish' : 'navNext');
    next.hidden = cur === screens.length - 1;
    dots.hidden = cur === screens.length - 1;
    if (focus) window.scrollTo({ top: 0, behavior: 'smooth' });
    updatePin();
  }

  back.addEventListener('click', () => show(cur - 1));
  next.addEventListener('click', () => show(cur + 1));
  document.addEventListener('keydown', (e) => {
    if (e.target.closest('input, textarea, select, summary') || e.altKey || e.ctrlKey || e.metaKey) return;
    if (e.key === 'ArrowRight' && cur < screens.length - 1) show(cur + 1);
    if (e.key === 'ArrowLeft' && cur > 0) show(cur - 1);
  });
  document.body.classList.add('wizard');
  show(0, false);
  window.wizard = { show: (i) => show(i), current: () => cur };
}

// ---------------------------------------------------------------------------
// Paso 1: ¿está ya fijada? Chrome lo dice (action.getUserSettings). Mientras no
// lo esté, una señal animada apunta arriba a la derecha, donde está la pieza de
// puzle; al fijarla, la señal se va y aparece «¡Hecho!».
// ---------------------------------------------------------------------------
var pinned = false;   // var: show() la consulta antes de llegar aquí
function updatePin() {
  const onStep1 = document.body.dataset.step === '0';
  document.getElementById('pinHint').hidden = pinned || !onStep1;
  document.getElementById('pinOk').hidden = !pinned;
}
async function checkPinned() {
  try {
    const was = pinned;
    pinned = !!(await chrome.action.getUserSettings()).isOnToolbar;
    updatePin();
    return !was && pinned;
  } catch {
    return false;   // Chrome sin esta API: queda la señal
  }
}
checkPinned();
chrome.action?.onUserSettingsChanged?.addListener((s) => { pinned = !!s.isOnToolbar; updatePin(); });
// Respaldo para versiones de Chrome sin el evento
setInterval(() => { if (document.body.dataset.step === '0' && !pinned) checkPinned(); }, 1500);

// Paso 2: «Mis IAs» se configura en el panel lateral. El botón lo abre (o el
// icono de la extensión) y su «Confirmar» pasa a la pantalla siguiente. Si el
// panel no se puede abrir, se despliega la lista aquí mismo.
{
  const stepAis = [...document.querySelectorAll('.steps > li')].indexOf(document.querySelector('.step-ais'));
  const chosen = document.getElementById('aiChosen');
  const here = document.getElementById('aiHere');
  let windowId;
  chrome.windows?.getCurrent?.().then((w) => { windowId = w.id; }).catch(() => {});

  async function showChosen() {
    let ids = [];
    try { ({ aiTargets: ids = [] } = await chrome.storage.local.get({ aiTargets: [] })); } catch {}
    const names = AI_TARGETS.filter((x) => ids.includes(x.id)).map((x) => x.name);
    chosen.textContent = names.length ? '✓ ' + names.join(' · ') : '';
  }
  showChosen();

  document.getElementById('openPanel').addEventListener('click', () => {
    // sidePanel.open necesita el clic: nada asíncrono antes
    try {
      const sidebar = globalThis.browser?.sidebarAction;
      if (chrome.sidePanel?.open) {
        chrome.sidePanel.setOptions({ path: 'options/panel.html?from=welcome' }).catch(() => {});
        chrome.sidePanel.open({ windowId }).catch(() => { here.open = true; });
      } else if (sidebar?.open) {
        // Firefox: la barra lateral (setPanel sin esperar: open necesita el clic)
        sidebar.setPanel({ windowId, panel: chrome.runtime.getURL('options/panel.html?from=welcome') }).catch(() => {});
        sidebar.open().catch(() => { here.open = true; });
      } else {
        here.open = true;
      }
    } catch { here.open = true; }
  });

  chrome.runtime?.onMessage?.addListener((msg) => {
    if (msg?.type === 'aisConfirmed' && window.wizard?.current() === stepAis) window.wizard.show(stepAis + 1);
  });
  chrome.storage.onChanged?.addListener((ch, area) => {
    if (area !== 'local' || !ch.aiTargets) return;
    showChosen();
    if (!document.querySelector('#aiMenu .ai-perm.flash')) renderAiMenu(document.getElementById('aiMenu'));
  });
}

// Paso 3: «Abre tu chat en {ai}…» con el nombre de cada IA escribiéndose solo
{
  const h = document.querySelector('.typing-title');
  const [before, after = ''] = t('step2Typing').split('{ai}');
  const name = document.createElement('span');
  name.className = 'typing';
  h.replaceChildren(before, name, after);
  const names = [...document.querySelectorAll('.chips span')].map((x) => x.textContent);
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let i = 0, n = 0, del = false;
  (function tick() {
    const w = names[i % names.length];
    if (still) { name.textContent = w; i++; return setTimeout(tick, 1600); }
    n += del ? -1 : 1;
    name.textContent = w.slice(0, n);
    let wait = del ? 45 : 95;
    if (!del && n === w.length) { del = true; wait = 1400; }
    else if (del && n === 0) { del = false; i++; wait = 300; }
    setTimeout(tick, wait);
  })();
}


// «Compártela» en la pantalla final, debajo de la donación (2.2.9)
renderShare(document.getElementById('shareBox'), { big: true });
