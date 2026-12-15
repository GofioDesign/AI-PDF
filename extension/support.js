// «Apoya el proyecto» (2.2.12): franja con el mismo formato que el aviso «¿Te está siendo útil?»
// de la vista. renderSupport(box, { rate }) en la página de novedades (con «Valórala») y en la
// bienvenida (sin ella: aún no la ha usado). Donar va directo a PayPal; «Compártela» es share.js.
const SUPPORT_REVIEW = 'https://chromewebstore.google.com/detail/debjfadjodahfmiabgdclllhgoggaiap/reviews';
const SUPPORT_IDEAS = 'https://github.com/GofioDesign/IA-PDF.MD.IA/issues';

function renderSupport(box, opts = {}) {
  const tr = (k) => chrome.i18n.getMessage(k) || k;
  const bar = document.createElement('section');
  bar.className = 'support-bar';
  bar.setAttribute('aria-label', tr('supportTitle'));

  const icon = document.createElement('div');
  icon.className = 'support-icon';
  icon.setAttribute('aria-hidden', 'true');
  icon.textContent = '♥';

  const body = document.createElement('div');
  body.className = 'support-body';
  const p = document.createElement('p');
  const strong = document.createElement('strong');
  strong.textContent = tr('supportTitle');
  p.append(strong, ' ', tr('supportText'));

  const actions = document.createElement('div');
  actions.className = 'support-actions';
  const link = (cls, href, label, mark) => {
    const a = document.createElement('a');
    a.className = 'sbtn ' + cls;
    a.href = href; a.target = '_blank'; a.rel = 'noopener';
    if (mark) { const s = document.createElement('span'); s.className = 'sbtn-mark'; s.setAttribute('aria-hidden', 'true'); s.textContent = mark; a.append(s, ' '); }
    a.append(label);
    return a;
  };
  actions.append(link('primary', 'https://paypal.me/gofiodesign', tr('supportDonate'), '♥'));
  if (typeof renderShare === 'function') renderShare(actions);
  if (opts.rate) actions.append(link('', SUPPORT_REVIEW, tr('supportRate'), '★'));
  actions.append(link('', SUPPORT_IDEAS, tr('supportIdeas'), '💡'));

  body.append(p, actions);
  bar.append(icon, body);
  box.append(bar);
  return bar;
}
