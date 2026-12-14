// «Compártela» (2.2.9): botón que despliega cómo compartir la extensión con quien le pueda servir.
// renderShare(box, { big }) en la bienvenida (pantalla final), la vista de impresión y su aviso de donación.
// Solo abre enlaces de compartir de cada red con el texto y la dirección de la tienda; no envía nada por su cuenta.
// Ficha de la tienda: Chrome Web Store o, en Firefox, addons.mozilla.org (slug elegido al subirla: FIREFOX.md)
const STORE_URL = location.protocol === 'moz-extension:'
  ? 'https://addons.mozilla.org/firefox/addon/ia-pdf-md-ia/'
  : 'https://chromewebstore.google.com/detail/debjfadjodahfmiabgdclllhgoggaiap';

function renderShare(box, opts = {}) {
  const tr = (k, s) => chrome.i18n.getMessage(k, s) || k;
  const text = tr('shareText').replace('{name}', tr('extName'));
  const u = encodeURIComponent(STORE_URL);
  const tx = encodeURIComponent(text);
  const both = encodeURIComponent(`${text} ${STORE_URL}`);
  // Solo redes libres y abiertas (pedido del usuario, 13-12-2026), más el correo y copiar el enlace.
  // Mastodon va por Share₂Fedi (código abierto), que pregunta la instancia y vale para todo el fediverso.
  const links = [
    ['Mastodon', `https://s2f.kytta.dev/?text=${both}`],
    ['Bluesky', `https://bsky.app/intent/compose?text=${both}`],
    ['diaspora*', `https://share.diasporafoundation.org/?title=${tx}&url=${u}`],
    [tr('shareMail'), `mailto:?subject=${encodeURIComponent(tr('extName'))}&body=${both}`],
  ];

  const det = document.createElement('details');
  det.className = 'share' + (opts.big ? ' share-big' : '');
  const sum = document.createElement('summary');
  sum.innerHTML = '<span class="share-heart" aria-hidden="true">♥</span> ';
  sum.append(tr('shareButton'));
  det.appendChild(sum);
  const menu = document.createElement('div');
  menu.className = 'share-menu';
  for (const [name, href] of links) {
    const a = document.createElement('a');
    a.href = href;
    a.target = '_blank';
    a.rel = 'noopener';
    a.textContent = name;
    a.addEventListener('click', () => { det.open = false; });
    menu.appendChild(a);
  }
  const copy = document.createElement('button');
  copy.type = 'button';
  copy.textContent = tr('shareCopy');
  copy.addEventListener('click', async () => {
    try { await navigator.clipboard.writeText(`${text} ${STORE_URL}`); } catch {}
    copy.textContent = tr('shareCopied');
    setTimeout(() => { copy.textContent = tr('shareCopy'); }, 2000);
  });
  menu.appendChild(copy);
  if (navigator.share) {
    const more = document.createElement('button');
    more.type = 'button';
    more.textContent = tr('shareMore');
    more.addEventListener('click', () => { navigator.share({ title: tr('extName'), text, url: STORE_URL }).catch(() => {}); det.open = false; });
    menu.appendChild(more);
  }
  det.appendChild(menu);
  document.addEventListener('click', (e) => { if (det.open && !det.contains(e.target)) det.open = false; });
  box.appendChild(det);
  return det;
}
