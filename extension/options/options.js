'use strict';
const t = (key) => chrome.i18n.getMessage(key) || '';
document.documentElement.lang = (chrome.i18n.getUILanguage() || 'es').split('-')[0];
document.title = `${t('extName')} · ${t('optionsTitle')}`;
document.querySelectorAll('[data-i18n]').forEach((el) => { el.textContent = t(el.dataset.i18n); });
renderAiMenu(document.getElementById('aiMenu'));
