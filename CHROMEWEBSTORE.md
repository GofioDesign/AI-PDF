# Chrome Web Store — IA → PDF · MD · IA

> Última actualización: 2026-12-07 · Versión 2.1.2
> Elemento existente: `debjfadjodahfmiabgdclllhgoggaiap` (antes «ChatGPT → Vista limpia + impresión», v1.5.1)

**Cómo subirla:** en la consola de desarrollador abre el elemento existente → **Package → Upload new package** → el zip del [último release](https://github.com/GofioDesign/IA-PDF.MD.IA/releases/latest) (o `dist/ai-pdf-<versión>.zip` de `./build.sh`). No crees un elemento nuevo, para conservar usuarios, valoraciones e ID.

**Al subir la 2.1.x, en la consola:**
- *Store listing → Description*: volver a pegar cada idioma (`store/descripciones/<idioma>.txt` o `store/descripciones.html`); desde la 2.1.0 llevan una viñeta sobre los artefactos de Claude.
- *Privacy practices → Host permissions*: pegar las justificaciones de abajo (permisos opcionales `*.claudeusercontent.com` y webs de IA de «Mis IAs»).
- La descripción breve, el nombre, las capturas y el resto de campos no cambian.

---

## 1. Store listing

**Nombre** (sale del manifest, traducido a 15 idiomas: «IA → PDF · MD · IA», «AI → PDF · MD · AI», «KI → PDF · MD · KI», «YZ → PDF · MD · YZ», «ИИ → PDF · MD · ИИ»)
```
IA → PDF · MD · IA
```

**Descripción breve** (sale del manifest)
```
Imprime o guarda en PDF tus chats de ChatGPT, Claude, Gemini, Copilot y otras IAs en una vista limpia, con código resaltado.
```

**Descripción** — usar `store/descripcion-combinada.txt` (todos los idiomas) o `store/descripciones/<idioma>.txt`. No volver a poner listas de nombres de IAs: Google lo considera keyword stuffing (rechazo «Yellow Argon»). Texto antiguo, solo como referencia:
```
Guarda en PDF o imprime tus conversaciones con cualquier IA en una vista limpia y fácil de leer: sin menús, botones ni barras laterales.

Antes funcionaba solo con ChatGPT; desde la versión 2.0 funciona con las principales IAs y con cualquier página web.

FUNCIONA CON
• ChatGPT
• Claude
• Gemini
• Microsoft Copilot
• Perplexity
• DeepSeek
• Grok
• Le Chat (Mistral)
• Cualquier otra web: imprime el contenido principal de la página.
• Texto seleccionado: si seleccionas una parte, imprime solo esa parte.

QUÉ OBTIENES
• Tus preguntas y las respuestas, en orden y bien separadas.
• Código con resaltado de sintaxis y el nombre del lenguaje.
• Tablas, listas, enlaces, imágenes y fórmulas matemáticas.
• Conversaciones completas, también las largas que la web carga a trozos.
• Un PDF siempre claro y legible, aunque uses el tema oscuro.

EN TU IDIOMA
Disponible en español, inglés, francés, alemán, italiano, portugués (Brasil y Portugal), neerlandés, polaco, turco, ruso, japonés, coreano y chino (simplificado y tradicional).

AJUSTES ANTES DE IMPRIMIR
• Edita el título del documento.
• Oculta tus mensajes y deja solo las respuestas.
• Muestra u oculta quién habla en cada mensaje.
• Modo compacto y tres tamaños de letra.
• Tema oscuro para leer en pantalla.
• Crédito discreto al pie del PDF, que puedes quitar con una casilla.

CÓMO SE USA
0. Fija la extensión en la barra (icono de la pieza de puzle → chincheta). Al instalarla verás una pantalla que te lo explica.
1. Abre la conversación.
2. Pulsa el icono de la extensión (o Alt+Shift+P).
3. Revisa la vista limpia que se abre en una pestaña nueva.
4. Pulsa «Imprimir / Guardar PDF» y elige «Guardar como PDF».

PRIVACIDAD
La extensión solo lee la pestaña cuando tú pulsas el icono. Todo se procesa en tu navegador: no envía tus conversaciones a ningún servidor, no usa analítica ni servicios de terceros. Solo guarda en tu navegador tus preferencias y un contador de usos para invitarte, de vez en cuando, a valorarla o a donar (siempre voluntario).

CÓDIGO ABIERTO
https://github.com/GofioDesign/IA-PDF.MD.IA

Si alguna IA deja de verse bien (cambian su web a menudo), avísanos en la página de issues y lo arreglamos.

Desarrollado por Gofio Design. Proyecto independiente, sin relación con OpenAI, Anthropic, Google, Microsoft ni el resto de servicios mencionados.

————————————————————

ENGLISH

Print or save as PDF your conversations with any AI in a clean, readable view — no menus, buttons or sidebars.

Works with ChatGPT, Claude, Gemini, Microsoft Copilot, Perplexity, DeepSeek, Grok and Le Chat, plus any other website (prints the main content) or just the text you select.

• Your prompts and the answers, in order.
• Syntax-highlighted code, tables, images and math formulas.
• Full conversations, including long ones loaded in chunks.
• Edit the title, hide your prompts, compact mode, three font sizes.

How to use: open the chat, click the extension icon (or Alt+Shift+P), then "Print / Save PDF".

Privacy: it only reads the tab when you click the icon. Everything is processed in your browser; nothing is sent anywhere.

Open source: https://github.com/GofioDesign/IA-PDF.MD.IA
Independent project, not affiliated with OpenAI, Anthropic, Google, Microsoft or the other services mentioned.
```

**Categoría:** Productividad (Productivity) — o Herramientas (Tools), la que tuviera la v1
**Idioma:** Español

**Imágenes**
- Icono 128×128 → `extension/icons/icon-128.png`
- Imagen promocional pequeña 440×280 (universal) → `store/chrome/promo-440x280.png` (copia en `store/promo-tile-440x280.png`)
- Marquesina 1400×560 (opcional, universal) → `store/chrome/marquesina-1400x560.png`
- Capturas 1280×800, PNG de 24 bits sin alfa (2.2.5, hechas por el usuario el 13-12-2026; ver `store/chrome/LEEME.md`):
  - interfaz real: `store/chrome/interfaz/es/` y `store/chrome/interfaz/en/` (01 vista, 02 Mis IAs, 03 oscuro, 04 destino, 05 pegar)
  - ilustraciones localizadas, una carpeta por idioma: `store/chrome/capturas/<idioma>/01-05.png`
  - sin texto: `store/chrome/ilustraciones/universal/`
- Las capturas antiguas (`store/screenshot-*.png`) son de la 2.0–2.1.

**Homepage URL:** https://github.com/GofioDesign/IA-PDF.MD.IA
**Support URL:** https://github.com/GofioDesign/IA-PDF.MD.IA/issues

---

## 2. Privacy practices

**Single purpose**
```
Creates a clean, printable view of the AI chat conversation (or other page content) in the current tab so the user can print it or save it as PDF.
```

**activeTab justification**
```
Gives temporary access to the current tab only when the user clicks the extension icon or presses the keyboard shortcut, so the extension can read the conversation shown on that page and build the print view. It never accesses tabs without that explicit user action.
```

**scripting justification**
```
Used together with activeTab to run the extraction script in the current tab after the user clicks the icon. The script collects the conversation's text, code blocks, tables and images, removes buttons and menus, and returns it to open the clean print view. All code is packaged in the extension; no remote code is executed.
```

**sidePanel justification**
```
When the user clicks the extension icon on a page that Chrome does not let extensions read (chrome:// pages, extension pages, the Chrome Web Store), the extension opens its side panel with a short explanation of where it works and the "My AIs" settings, instead of failing silently. The side panel only shows the extension's own page; it reads nothing from any website.
```

**storage justification**
```
Stores locally the user's print-view preferences (font size, compact mode, footer credit, show/hide prompts and labels), the install date and a local usage counter (used only to occasionally show an optional rating invitation and, at most once a year, an optional donation invitation; never transmitted), and temporarily holds the extracted conversation in session storage while the print view tab opens. Session data is cleared automatically when the browser closes.
```

**Host permissions** (desde la 2.1.0, solo **opcional**: no se pide al instalar ni al actualizar, y no desactiva la extensión)
```
Optional permission for https://*.claudeusercontent.com/*, requested only when the user clicks "Include the artifact" in the print view. Claude shows its artifacts (documents, pages, code) inside frames served from that domain, which activeTab does not cover. With this permission the extension reads the artifact that is open in the current tab, only after the user clicks the icon, to include it in the print view. Nothing is sent anywhere; everything stays in the browser.

Optional permissions for the AI chat sites (chatgpt.com, claude.ai, gemini.google.com, copilot.microsoft.com / copilot.com, perplexity.ai, grok.com, chat.mistral.ai, chat.deepseek.com). Each one is requested only when the user ticks that AI in "My AIs" (extension options or welcome page), to pass a conversation to it. With it the extension finds the tab of that AI that is already open and, after the user clicks the AI's button, adds a "Paste chat here" button next to its text box. The text is inserted only when the user clicks that button, and it is never sent: the user reviews it and sends it. Nothing is read from those sites and nothing is sent to any server.
```

**Remote code:** No, I am not using remote code.

**Data usage:** no marcar ninguna categoría · marcar las tres certificaciones.

**Privacy policy URL**
```
https://github.com/GofioDesign/IA-PDF.MD.IA/blob/main/PRIVACY.md
```

---

## Historial

| Versión | Fecha | Cambios | Estado |
|---|---|---|---|
| 2.2.7 | 2026-12-13 | Proyectos de Claude Code: el chat del proyecto y todos sus hilos (API de la web, con la sesión; opción «Hilos»). Ramas del chat (ChatGPT y Claude): las versiones al editar o regenerar se leen del árbol de la conversación en la API de cada web, con la sesión, y van al final de la vista, del .md y del .zip (opción «Otras ramas»). Sin permisos nuevos. | Pendiente de enviar |
| 2.2.6 | 2026-12-13 | Imágenes: extract.js las lee con la sesión de la web (ChatGPT y otras que no se ven fuera de ella) y viajan como data: reducidas (máx. 2000 px, 6 MB en total), así salen en el PDF. Nuevo botón «Descargar .zip»: el .md con imágenes, diseños (.html) y artefactos de Claude en archivos aparte. Sin permisos nuevos. | Pendiente de enviar |
| 2.2.5 | 2026-12-13 | **Nuevo nombre «IA → PDF · MD · IA»** (15 idiomas; sin `short_name`). Bienvenida, paso 2: botón «Abrir el panel de IAs» que abre «Mis IAs» en el panel lateral; su «Confirmar» pasa a la pantalla siguiente (lista en la página como respaldo). Nota de novedades. | Pendiente de enviar |
| 2.2.4 | 2026-12-13 | Bienvenida reordenada: 1 fijar, 2 configurar «Mis IAs» (también desde el icono, que abre el panel lateral), 3 abrir el chat, 4 guardar en PDF o .md o pasarlo a otra IA (ilustración con las tres opciones). «Mis IAs» avisa de que Chrome pedirá permiso y de que hay que pulsar «Permitir». | Pendiente de enviar |
| 2.2.3 | 2026-12-13 | Bienvenida: señal animada hacia la pieza de puzle mientras la extensión no está fijada y «¡Hecho!» al fijarla; privacidad en un bloque bien visible. Al pulsar el icono donde Chrome no deja leer (sus páginas, extensiones, la tienda) se abre un panel lateral que lo explica y deja elegir «Mis IAs». «⚙ Mis IAs» se despliega dentro de la vista de impresión. Novedades de la 2.2.0: se eligen «Mis IAs» ahí mismo. Permiso nuevo `sidePanel` (sin aviso al usuario). | Pendiente de enviar |
| 2.2.2 | 2026-12-13 | Bienvenida en pantallas: un paso por pantalla con Atrás / Siguiente (y flechas del teclado) y, al finalizar, «¡Todo listo!» con la donación en grande; trucos, lo próximo e historial, plegables debajo. Sin permisos nuevos. | Pendiente de enviar |
| 2.2.1 | 2026-12-13 | Los botones de donar (bienvenida, «Apoya el proyecto» y aviso anual) llevan directos a PayPal. Sin permisos nuevos. | Pendiente de enviar |
| 2.2.0 | 2026-12-13 | Nuevo: pasar el chat a otra IA o a otro modo. En «Mis IAs» (opciones de la extensión y paso 4 de la bienvenida) se marcan las IAs que usa cada uno (permiso opcional por web); sus botones copian el chat en Markdown, con una instrucción para la IA, y abren esa IA en una pestaña nueva o en la que ya está abierta, donde aparece un botón «Pegar aquí el chat» (no envía nada). Codex y Claude Code como «otro modo». Página de opciones; bienvenida nueva (cuatro pasos, «Lo próximo» e historial de versiones). Página de novedades al actualizar, en el idioma del usuario (solo en versiones con notas). Permisos opcionales nuevos (no desactivan la extensión al actualizar). | Pendiente de enviar |
| 2.1.3 | 2026-12-13 | ChatGPT (modos Chat, Work y Codex): carga la conversación desde el principio (los primeros turnos tardan en llegar), ya no imprime la conversación anterior al cambiar de modo (ChatGPT la deja oculta en la página) y los bloques de código nuevos salen con formato y lenguaje. Nuevo: exportar a Markdown (descargar .md o copiar), con las mismas opciones que el PDF. Sin permisos nuevos. | Pendiente de enviar |
| 2.1.2 (ficha) | 2026-12-07 | Rechazo «Keyword Stuffing» (01-12): «no más de 5 plataformas de IA en la descripción». La ficha del repo solo nombra ChatGPT, Claude y Gemini (más Copilot en la breve); se añade en todos los idiomas el enlace a la lista completa de webs (README). Hay que volver a pegar la descripción de **todos** los idiomas para que no quede ninguna con la lista antigua. | Pendiente de reenviar |
| 2.1.2 | 2026-11-30 | Perplexity: la respuesta ya no sale repetida (la cabecera fija de las tablas cambiaba el texto al hacer scroll) e incluye la pregunta del usuario en la nueva web. Sin permisos nuevos. | Pendiente de enviar |
| 2.1.1 | 2026-11-30 | Copilot: funciona en la nueva web (copilot.com, copilot.cloud.microsoft y m365.cloud.microsoft/chat); recorre las conversaciones largas sin repetir ni desordenar mensajes. Sin permisos nuevos. | Pendiente de enviar |
| 2.1.0 | 2026-11-30 | Claude: imprime los artefactos (el abierto en el panel o en su propia página, con permiso opcional para *.claudeusercontent.com; y los del antiguo panel de artefactos, sin permisos nuevos). | Pendiente de enviar |
| 2.0.0 | 2026-11-22 | Rechazada por «Yellow Argon» (lista de nombres de IAs en la descripción = keyword stuffing). Corregido: nombres solo en una frase (ChatGPT, Claude o Gemini) y sin lista de empresas. Reenviada. | Aprobada (2026-11-22) |
| 2.0.0 (1.er envío) | 2026-11-22 | Nombre «IA → PDF»; 15 idiomas; crédito opcional al pie; invitaciones locales a valorar (cada 5 usos) y donar (1 vez al año). Pantalla de bienvenida (es/en) al instalar y al actualizar desde la 1.x; icono nuevo. Reescritura: soporte para varias IAs, cualquier web y selección; recorre chats largos; opciones de vista; sin permisos de host | Borrador |
| 1.5.1 | 2025-09-29 | Versión anterior (solo ChatGPT) | Publicada |
