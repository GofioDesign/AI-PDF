'use strict';
const t = (key) => chrome.i18n.getMessage(key) || '';
document.documentElement.lang = (chrome.i18n.getUILanguage() || 'es').split('-')[0];
document.title = `${t('extName')} · ${t('optionsTitle')}`;
document.querySelectorAll('[data-i18n]').forEach((el) => { el.textContent = t(el.dataset.i18n); });
renderAiMenu(document.getElementById('aiMenu'));

// Panel lateral: abierto desde la bienvenida no lleva la nota de «no se puede
// leer esta página»; «Confirmar» avisa a la bienvenida (pasa de pantalla) y cierra.
if (document.body.classList.contains('panel')) {
  const from = new URLSearchParams(location.search).get('from');
  // «sidebar»: Firefox, barra lateral abierta a mano desde su menú (sin la nota)
  if (from === 'welcome' || from === 'sidebar') document.querySelector('.panel-note').hidden = true;
  if (from === 'welcome') chrome.sidePanel?.setOptions({ path: 'options/panel.html' }).catch(() => {});
  // Firefox: la bienvenida y el icono cambian el panel de esa ventana; se vuelve al de siempre
  if (from !== 'sidebar' && !chrome.sidePanel) {
    chrome.windows?.getCurrent?.().then((w) => globalThis.browser?.sidebarAction?.setPanel({ windowId: w.id, panel: null })).catch(() => {});
  }
  document.getElementById('panelDone').addEventListener('click', async () => {
    const sidebar = globalThis.browser?.sidebarAction;
    if (!chrome.sidePanel && sidebar?.close) sidebar.close().catch(() => {});   // Firefox: dentro del clic
    try { await chrome.runtime.sendMessage({ type: 'aisConfirmed' }); } catch {}
    if (!chrome.sidePanel) return;
    try { const w = await chrome.windows.getCurrent(); await chrome.sidePanel.close({ windowId: w.id }); } catch { window.close(); }
  });
}
