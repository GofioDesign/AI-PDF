// IAs a las que se puede pasar un chat (vista de impresión y service worker).
// origins: permiso opcional que se pide al marcarla en «Mis IAs»; con él la
// extensión encuentra su pestaña abierta y pone el botón «Pegar aquí».
// tabs/exclude: qué pestañas cuentan como suyas; input: su campo de texto.
'use strict';
globalThis.AI_TARGETS = [
  { id: 'chatgpt', name: 'ChatGPT', url: 'https://chatgpt.com/', origins: ['https://chatgpt.com/*'],
    exclude: '^https://chatgpt\\.com/codex', input: ['#prompt-textarea', 'div.ProseMirror[contenteditable="true"]'] },
  { id: 'claude', name: 'Claude', url: 'https://claude.ai/new', origins: ['https://claude.ai/*'],
    exclude: '^https://claude\\.ai/code', input: ['div.ProseMirror[contenteditable="true"]'] },
  { id: 'gemini', name: 'Gemini', url: 'https://gemini.google.com/app', origins: ['https://gemini.google.com/*'],
    input: ['rich-textarea .ql-editor', '.ql-editor[contenteditable="true"]'] },
  { id: 'copilot', name: 'Copilot', url: 'https://copilot.microsoft.com/',
    origins: ['https://copilot.microsoft.com/*', 'https://copilot.com/*', 'https://www.copilot.com/*'],
    input: ['textarea#userInput'] },
  { id: 'perplexity', name: 'Perplexity', url: 'https://www.perplexity.ai/',
    origins: ['https://www.perplexity.ai/*', 'https://perplexity.ai/*'], input: ['#ask-input'] },
  { id: 'grok', name: 'Grok', url: 'https://grok.com/', origins: ['https://grok.com/*'], input: [] },
  { id: 'mistral', name: 'Le Chat', url: 'https://chat.mistral.ai/chat', origins: ['https://chat.mistral.ai/*'], input: [] },
  { id: 'deepseek', name: 'DeepSeek', url: 'https://chat.deepseek.com/', origins: ['https://chat.deepseek.com/*'],
    input: ['textarea#chat-input'] },
  // Otro modo de la misma IA: trabajan sobre código, el chat se pasa como contexto de la tarea
  { id: 'codex', name: 'Codex', mode: true, code: true, url: 'https://chatgpt.com/codex', origins: ['https://chatgpt.com/*'],
    tabs: ['https://chatgpt.com/codex*'], input: ['#prompt-textarea', 'div.ProseMirror[contenteditable="true"]'] },
  { id: 'claudecode', name: 'Claude Code', mode: true, code: true, url: 'https://claude.ai/code', origins: ['https://claude.ai/*'],
    tabs: ['https://claude.ai/code*'], input: ['div.ProseMirror[contenteditable="true"]'] }
];
// Si el campo propio no aparece, el primer cuadro de texto visible
globalThis.AI_INPUT_FALLBACK = ['[contenteditable="true"][role="textbox"]', '[contenteditable="true"]', 'textarea'];
