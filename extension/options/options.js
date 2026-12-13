'use strict';
const t = (key) => chrome.i18n.getMessage(key) || '';
document.documentElement.lang = (chrome.i18n.getUILanguage() || 'es').split('-')[0];
document.title = `${t('extName')} · ${t('optionsTitle')}`;
document.querySelectorAll('[data-i18n]').forEach((el) => { el.textContent = t(el.dataset.i18n); });
renderAiMenu(document.getElementById('aiMenu'));

// Panel lateral: abierto desde la bienvenida no lleva la nota de «no se puede
// leer esta página»; «Confirmar» avisa a la bienvenida (pasa de pantalla) y cierra.
if (document.body.classList.contains('panel')) {
  if (new URLSearchParams(location.search).get('from') === 'welcome') {
    document.querySelector('.panel-note').hidden = true;
    chrome.sidePanel?.setOptions({ path: 'options/panel.html' }).catch(() => {});
  }
  document.getElementById('panelDone').addEventListener('click', async () => {
    try { await chrome.runtime.sendMessage({ type: 'aisConfirmed' }); } catch {}
    try { const w = await chrome.windows.getCurrent(); await chrome.sidePanel.close({ windowId: w.id }); } catch { window.close(); }
  });
}
