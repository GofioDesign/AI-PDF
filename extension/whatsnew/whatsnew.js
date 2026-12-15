'use strict';
// Novedades tras actualizar. whatsnew.html?from=<versión anterior> muestra las
// notas de las versiones posteriores a esa; sin «from», todas.
// Las notas vienen de _locales (news_<versión>, generadas por tools/news.py).
const t = (key) => chrome.i18n.getMessage(key) || '';

// Los mensajes pueden llevar <strong>: se convierte a elementos, sin innerHTML.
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

function newer(a, b) {   // ¿a > b? (versiones x.y.z)
  const pa = String(a).split('.').map(Number), pb = String(b).split('.').map(Number);
  for (let i = 0; i < Math.max(pa.length, pb.length); i++) {
    if ((pa[i] || 0) !== (pb[i] || 0)) return (pa[i] || 0) > (pb[i] || 0);
  }
  return false;
}

const current = chrome.runtime.getManifest().version;
const from = new URLSearchParams(location.search).get('from');

document.documentElement.lang = (chrome.i18n.getUILanguage() || 'es').split('-')[0];
document.title = `${t('extName')} · ${current}`;
document.querySelectorAll('[data-i18n]').forEach((el) => fill(el, t(el.dataset.i18n)));
document.getElementById('kicker').textContent = t('newsKicker').replace('{v}', current);
document.getElementById('moreLink').href = t('moreUrl');

const versions = t('newsVersions').split(',').filter((v) => v && !newer(v, current) && (!from || newer(v, from)));
const box = document.getElementById('notes');
versions.forEach((v, i) => {
  const sec = document.createElement('section');
  sec.className = 'release' + (i === 0 ? ' current' : '');
  const h = document.createElement('h2');
  h.textContent = t('newsVersion').replace('{v}', v);
  const ul = document.createElement('ul');
  for (const line of t('news_' + v.replace(/\./g, '_')).split('\n')) {
    if (!line.trim()) continue;
    const li = document.createElement('li');
    fill(li, line);
    ul.append(li);
  }
  sec.append(h, ul);
  box.append(sec);
});

// Quien llega desde antes de la 2.2.0 elige aquí sus IAs (como en el paso 4 de
// la bienvenida), sin tener que buscar las opciones
if (versions.includes('2.2.0')) {
  document.getElementById('pickAis').hidden = false;
  renderAiMenu(document.getElementById('aiMenu'));
}

// «Apoya el proyecto»: donar, compartir, valorar e ideas, arriba y a la vista
renderSupport(document.getElementById('support'), { rate: true });

// «No abrir esta página en las próximas actualizaciones»
const off = document.getElementById('off');
chrome.storage.local.get('newsOff').then(({ newsOff }) => { off.checked = !!newsOff; });
off.addEventListener('change', () => chrome.storage.local.set({ newsOff: off.checked }));
