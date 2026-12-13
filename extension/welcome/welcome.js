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

// Si eliges las IAs desde el panel lateral (icono de la extensión), refresca el paso 2
chrome.storage.onChanged?.addListener((ch, area) => {
  if (area === 'local' && ch.aiTargets && !document.querySelector('#aiMenu .ai-perm.flash')) renderAiMenu(document.getElementById('aiMenu'));
});
