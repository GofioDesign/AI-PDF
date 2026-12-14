# IA → PDF · MD · IA — contexto para Claude

Extensión de Chrome (Manifest V3) de **Gofio Design**, también para **Firefox** desde la 2.3.0 (ver abajo), (Juan Alberto) para **imprimir o guardar en PDF conversaciones con IAs** en una vista limpia: sin menús, botones ni barras laterales, con código resaltado, tablas, fórmulas e imágenes.

- Nombre traducido según idioma (desde la 2.2.5, elegido por el usuario el 13-12-2026): «IA → PDF · MD · IA», «AI → PDF · MD · AI», «KI → PDF · MD · KI», «YZ → PDF · MD · YZ», «ИИ → PDF · MD · ИИ»… Antes «IA → PDF». Sin `short_name` en el manifest (pasaría de 12 caracteres).
- Es la **2.0.0 del ítem existente** `debjfadjodahfmiabgdclllhgoggaiap` de la Chrome Web Store (antes «ChatGPT → Vista limpia + impresión», v1.5.1). Nunca crear un ítem nuevo: se pierden usuarios, valoraciones e ID, y los duplicados están prohibidos.
- **Estado:** la 2.0.0 fue rechazada una vez por «keyword stuffing» (Yellow Argon), se corrigió y **Google la aprobó** (22-11-2026). Publicada después la **2.1.2** (estadísticas de la tienda: 1.5.1, 2.0.0, 2.1.2); de la 2.1.3 en adelante, pendientes de enviar (14-12-2026).
- Repo: https://github.com/GofioDesign/IA-PDF.MD.IA (renombrado el 13-12-2026; antes `AI-PDF` y `ai-chat-print`). Zips en los *Releases* de GitHub (los crea el workflow, ver abajo).
- El usuario habla en **español**; responde en español.

## Estructura

```
extension/
  manifest.json     permisos: activeTab + scripting + storage + sidePanel (2.2.3; sin aviso). Host solo opcionales. Atajo Alt+Shift+P
  background.js     al pulsar el icono inyecta extract.js en la pestaña, guarda el resultado en
                    chrome.storage.session (doc_<id>) y abre print/print.html?id=<id> al lado.
                    Si no encuentra mensajes: insignia «!» roja 4 s. Bienvenida al instalar o al actualizar desde 1.x.
  extract.js        se inyecta en la página; su valor final (una promesa) es lo que recibe el service worker
  print/            vista de impresión: print.html|css|js (saneado propio del HTML, opciones, avisos)
                    y markdown.js: toMarkdown(main#doc, opts) → .md de lo que se ve (botones «Descargar .md» y «Copiar Markdown»)
  targets.js        IAs destino de «Pasar a» (AI_TARGETS); aimenu.js: lista «Mis IAs»
  share.js|css      botón «Compártela»
  options/          página de opciones y panel lateral (panel.html)
  lib/              highlight.js (+ licencia) y su tema github, marked, zip.js
  welcome/          bienvenida en pantallas (asistente en welcome.js: Atrás/Siguiente, puntos, flechas; al final «¡Todo listo!» con la donación en grande): 4 pasos (1 fijar, 2 «Mis IAs»: botón que abre el panel lateral, cuyo «Confirmar» manda `aisConfirmed` y pasa de pantalla; 3 «Abre tu chat en {ai}» con el nombre escribiéndose; 4 guardar o «Pasar a»), trucos, «Lo próximo» (roadmap: ROADMAP en locales.py), historial plegable (HISTORY en locales.py; añade cada versión nueva) y botón grande de donar. Roadmap e historial también en el README
  whatsnew/         novedades al actualizar (?from=<versión anterior>): notas de las versiones posteriores
  _locales/         15 idiomas, GENERADOS por tools/locales.py
  icons/            hoja con estrellas, bandas PDF (rojo) y MD (verde) del mismo ancho y flecha azul saliendo (2.2.5; `cd store/icon-options && python3 icon.py`)
tools/
  locales.py        FUENTE ÚNICA de los textos de los 15 idiomas → `python3 tools/locales.py` regenera _locales
  news.py           notas de novedades por versión (15 idiomas); locales.py las incluye
  store_descriptions.py / store_combined.py   generan las descripciones de la tienda por idioma y la combinada (<10 000, lo comprueba el script)
store/              capturas (chrome/vista, chrome/LEEME.md), bienvenida/, ejemplo.pdf, og/, descripciones (descripciones/<idioma>.txt, descripcion-combinada.txt)
build.sh            genera dist/ia-pdf-md-ia-<versión>.zip (archivos en la raíz del zip) y, con tools/firefox.py, dist/ia-pdf-md-ia-<versión>-firefox.zip
.github/workflows/release.yml   al llegar a main una versión nueva del manifest, crea el release v<versión> con el zip
tools/release_notes.py         notas del release = fila de esa versión en el Historial de CHROMEWEBSTORE.md
CHROMEWEBSTORE.md   campos de la ficha y de privacidad
FIREFOX.md          versión de Firefox: qué cambia y cómo subirla a addons.mozilla.org (AMO)
```

Para cambiar un texto: edítalo en `tools/locales.py` (los 15 idiomas) y ejecuta el script; **no edites los messages.json a mano**.

## Cómo extrae (extract.js)

- `ADAPTERS`: uno por sitio con `match` (regex de host o función), `selector` de los nodos de mensaje, `role(el)` → `user`/`assistant`, `content(el)` opcional y `title(t)` para limpiar el título de la pestaña.
  - Probados a fondo: **ChatGPT, Claude (incluidas conversaciones largas), Gemini y Copilot**.
  - **ChatGPT** (2.1.3): modos Chat, Work y Codex (selector «ChatGPT/Codex» y conmutador Chat/Work), mismo DOM. Al cambiar de modo ChatGPT deja la conversación anterior **montada y oculta** en otro `<main>`: `currentItems` y el contenido principal solo cuentan nodos con `checkVisibility()`. Los primeros turnos llegan >2 s después de subir arriba: `settle: 4000` (ms sin cambios antes de recorrer). Bloques de código `div[data-code-block]`, a veces sin `<pre>` (`CODE_BOX`).
  - **Perplexity** (2.1.2): pregunta en `[data-message-bubble]`, respuesta en `.prose`. Las tablas tienen una cabecera fija clonada (`[aria-hidden="true"]:has(table)`) que solo existe mientras la tabla está a la vista: la clave de cada mensaje (`keyText`) se calcula sin lo que `cleanNode` quita, para que no cambie con el scroll. Probado con un turno.
  - Con adaptador pero sin probar a fondo: DeepSeek, Grok, Le Chat.
  - **Copilot** (2.1.1): copilot.microsoft.com → copilot.com, que manda al chat de `copilot.cloud.microsoft` (o `m365.cloud.microsoft/chat`); exige sesión. Interfaz Fluent (`.fai-UserMessage__message`, `[data-testid="markdown-reply"]`) en una lista **virtual** que solo monta ~7 turnos y reutiliza nodos: el adaptador da `key` (por `data-virtualizer-key`, gana la última lectura), `order` (por `data-virtualizer-index`) y `step` (salta al final del último turno montado). Solo carga si la pestaña está visible.
  - Genérico: cualquier web con `[data-message-author-role]`.
- **Sin adaptador** imprime el contenido principal (`main article, article, main, [role=main]` o `body`). **Con texto seleccionado** imprime solo la selección, en cualquier web.
- Recorre la conversación entera haciendo scroll en su contenedor (`scrollParent`) para cargar los chats que llegan a trozos, deduplica mensajes y vuelve a la posición original.
- `cleanNode` quita la interfaz (`REMOVE`: botones, copiar, feedback, iconos…) y conserva texto, código (también CodeMirror `.cm-line`), fórmulas, tablas, imágenes y enlaces.
- En print.js todo el HTML pasa por `sanitize()` con listas blancas de etiquetas y atributos.
- **Artefactos de Claude** (2.1.0): Claude los pinta en marcos de `<uuid>.frame.claudeusercontent.com` (el panel del chat es un iframe de `claude.ai/code/artifact/…` que anida ese marco; la página propia es `claude.ai/artifact/<id>`). `activeTab` no llega ahí: el permiso **opcional** `https://*.claudeusercontent.com/*` lo pide la vista de impresión con el botón «Incluir el artefacto»; luego background.js inyecta `frames.js` + `extract.js` en todos los marcos y se queda con el de más texto. Los **diseños** (tipo «Design», vista de lienzo) pintan cada página en un iframe `srcdoc` del mismo origen (sin host propio: por eso el filtro mira `window.origin`); extract.js copia el HTML ya pintado de cada página y print.js lo muestra en un iframe `sandbox` escalado a una hoja por página (`.board`). Solo se lee el artefacto **abierto**; las tarjetas cerradas (`[data-opens-artifact]`) no tienen contenido. Los artefactos antiguos (herramienta `artifacts` / `create_file` en outputs) se leen de `/api/organizations/<org>/chat_conversations/<id>` y se muestran con `marked` (lib/).

## Pasar el chat a otra IA (2.2.0)

- `extension/targets.js` (`AI_TARGETS`): IAs destino con `url`, `origins` (permiso **opcional** que se pide al marcarla en «Mis IAs»), `tabs`/`exclude` (qué pestañas son suyas; Codex y Claude Code son «otro modo» en el mismo dominio) e `input` (selectores de su cuadro de texto).
- «Mis IAs» (`aimenu.js`, `renderAiMenu`) está en: la **página de opciones** (`options/`), el **paso 2 de la bienvenida** (plegado; lo normal es el panel lateral), la **página de novedades** si la actualización cruza la 2.2.0, el **panel lateral** (`options/panel.html`) y desplegado **dentro de la vista** con «⚙ Mis IAs» (`storage.onChanged` refresca los botones).
- **Panel lateral** (2.2.3): al pulsar el icono en una página que Chrome no deja leer (`isRestricted`: chrome://, chrome-extension://, la tienda…) o si la inyección falla, background.js abre `sidePanel` (sin `await` antes: necesita el clic) con `panelNote` y «Mis IAs»; si no puede, el «!» de siempre.
- **Bienvenida, paso 1**: `chrome.action.getUserSettings().isOnToolbar` (y `onUserSettingsChanged`) decide si se ve la señal animada hacia la pieza de puzle o «¡Hecho!». Instalación nueva → bienvenida; actualización → novedades (`whatsnew/`).
- La vista copia `markdown()` (con la instrucción `handoffPrompt`/`handoffCode`) al portapapeles y manda `transfer` a background.js, que abre la IA o reutiliza su pestaña (`tabs.query` por URL solo funciona con el permiso) e inyecta `pasteButton`: un botón «Pegar aquí el chat» sobre el cuadro. Al pulsarlo pega el chat como **adjunto .md limpio** (`paste` sintético con un `File`) y escribe la instrucción en el cuadro; si la web no cancela ese pegado (no recoge archivos), va todo como texto y, si el editor no lo recoge en 300 ms, `execCommand('insertText')`. **Nunca envía.** Sin permiso queda el Ctrl+V.
- Probado en la web: ChatGPT sin sesión (textarea) y Gemini (Quill procesa el pegado con retraso: por eso la espera; sin ella el texto salía dos veces). Claude (ProseMirror) y el adjunto .md, pendientes de probar con la extensión instalada.

## Vista de impresión

- Opciones (guardadas en `storage`): mostrar mis mensajes, quién habla, índice, compacto, tema oscuro en pantalla, tamaño de letra y **crédito al pie «Generado con IA → PDF · MD · IA · gofiodesign.eu», activado por defecto**.
- Título editable con un clic.
- **Imágenes y .zip** (2.2.6): `inlineImages` (al principio de extract.js) pide cada imagen con la sesión de la página (`fetch` con credenciales y, si falla, sin ellas), la reduce (máx. 2000 px, WebP) y la deja como `data:` con la dirección original en `data-orig` (el .md suelto enlaza esa dirección). Presupuesto 6 MB por la cuota de 10 MB de `storage.session`. «Descargar .zip» (`zipFiles` en print.js, `lib/zip.js` sin compresión): `<título>/<título>.md`, `images/`, `designs/` (HTML de cada página de un diseño) y `artifacts/` (original de cada artefacto). Probado en local con una imagen que exige cookie; **pendiente de probar en ChatGPT real**.
- **Claude Code** (2.2.7): en `claude.ai/code/project/chan_…`, `claudeCodeProject()` no lee el DOM (lista virtual y un hilo abierto cada vez) sino la API de la web con `anthropic-version: 2023-06-01`: `/v1/code/channels/<chan>` (nombre), `/timeline?limit=100&cursor=` (chat del proyecto, lo más nuevo primero) y `/threads/<id del mensaje raíz>` (hilo entero). Mensajes en Markdown (`md`), rol por `author_account_id` (persona) frente a sesión de Claude; adjuntos e `attached_outputs` como notas o enlaces. Probado en el proyecto real del usuario (142 mensajes, 13 hilos).
- **Elegir hilos y ramas** (2.2.7): en la barra, un desplegable por sección (`picker` en print.js: «Hilos (n/total)», «Otras ramas») con Todos, Ninguno y una casilla por cada uno; lo desmarcado queda `hidden` (`.extra-group`) y no sale en el PDF, el .md ni el .zip. No se guarda: cada vista empieza con todo marcado. Pedido por el usuario el 13-12-2026.
- **Ramas** (2.2.7): `branchesOf(nodes, hoja)` en extract.js; ChatGPT: `/api/auth/session` (accessToken) + `/backend-api/conversation/<id>` (`mapping`, `current_node`; imágenes por `files/download/<id>`); Claude: la misma petición `tree=True` de los artefactos (`claudeConversation`, `current_leaf_message_uuid`). Cada rama = desde donde se separa del camino visible hasta su hoja (máx. 20), en Markdown, renderizada con `marked` en `.branches`. Probado con datos simulados; **pendiente en webs reales**.
- **Markdown** (2.1.3): `toMarkdown` es una función pura sobre la vista ya saneada; respeta mis mensajes, quién habla y título editado; con el crédito activado, en vez del pie añade solo la nota `mdCredit` («Conversión desde {ai} facilitada por {name} de Gofio Design», {name} = `extShortName` enlazado, para que siga al nombre si cambia). Código con ``` y lenguaje, tablas GFM, fórmulas `$…$`/`$$…$$` (del TeX de KaTeX), imágenes `https` como `![]()`, las demás como «[imagen]». El hilo «pasar un chat a otra IA» la reutilizará para el traspaso (usa «Copiar»).
- Enlace «Más extensiones · Apoya el proyecto» a la página de extensiones de gofiodesign.eu en el idioma del usuario (`moreUrl`). **Los botones de donar van directos a https://paypal.me/gofiodesign** (bienvenida, «Apoya el proyecto» y aviso anual).
- Avisos (`maybeAsk`, todo en `chrome.storage.local`):
  - Valoración **cada 5 usos**; un uso = abrir la vista de impresión.
  - Desde la 3.ª vez sale «No volver a mostrar».
  - Donación: modal como mucho una vez al año desde la instalación.
  - Nunca los dos avisos a la vez.

- **Beta** (2.2.8): etiqueta `.beta` (texto `beta`, aviso `betaHint`) en «Pasar a», «Descargar .zip» y los desplegables de hilos y ramas; en la tienda, «(en pruebas)» en esas funciones. Quitarla cuando se prueben en webs reales.

- **Compártela** (2.2.9): `extension/share.js` + `share.css`, `renderShare(box, {big})` en la vista (junto a «Apoya el proyecto»), en el aviso de donación y en la pantalla final de la bienvenida. Enlaces de compartir de cada red con `shareText` y la ficha de la tienda (`STORE_URL`); «Más opciones…» con `navigator.share` si existe.

- **Índice** (2.2.10): `buildToc()` en print.js rellena `nav#toc` (casilla «Índice», `toc` en OPTS) con una entrada por pregunta (o por la respuesta siguiente si se ocultan mis mensajes) y por cada hilo o rama visible; se rehace al cambiar opciones o desplegables. markdown.js lo copia como lista con enlaces a `<a id="toc-n">`. Los enlaces internos se conservan en el PDF de Chrome.

## Firefox (2.3.0)

- Una sola base de código. `tools/firefox.py` copia `extension/` a `dist/firefox/` y cambia: manifest (`background.scripts` con targets.js, `sidebar_action` en vez de `side_panel`/`sidePanel`, `action.default_area: navbar`, gecko id **`ia-pdf-md-ia@gofiodesign.eu`, que no se puede cambiar nunca**, `strict_min_version 140.0`, `data_collection_permissions: none`) y textos (`FX`: step1Text, reviewText, permNote en 15 idiomas; en el resto «Chrome» → «Firefox»; falla si queda alguno).
- El JS detecta Firefox solo: `importScripts` si existe; `browser.sidebarAction` si no hay `chrome.sidePanel` (setPanel + open sin `await`, necesitan el clic); tienda AMO (`addons.mozilla.org/firefox/addon/ia-pdf-md-ia/`) si `location.protocol === 'moz-extension:'`; `isRestricted` incluye about:, moz-extension:, addons.mozilla.org…
- Si añades un texto que nombre Chrome o una API solo de Chrome, revisa `tools/firefox.py` y la detección. El workflow pasa `web-ext lint` (0 errores; los avisos de sidePanel/onUserSettingsChanged son esperados).
- **Sin probar aún en un Firefox real** (la nube no descarga Firefox); el usuario lo prueba con `about:debugging` → «Cargar complemento temporal».

## Capturas de la tienda

- `node tools/screens/shots.js [idiomas]` genera `store/chrome/vista/<idioma>/01-05.png` con la vista real (stub de `chrome.*`, chats de ejemplo en `T`: español para `es`, inglés para el resto). `python3 tools/screens/pages.py` genera el `README.md` de cada carpeta, la página «Ver capturas» enlazada desde cada descripción (`SHOTS_URL`). Repetir ambos si cambia la vista. `shots.js` también regenera `store/ejemplo.pdf`.
- `node tools/screens/welcome.js [idiomas]` genera `store/bienvenida/<idioma>/01-05.png` (por defecto es y en): cada paso de la bienvenida y la pantalla final. Repetir si cambia la bienvenida.
- **Historial**: cada versión nueva va en `tools/news.py` (si tiene cambios visibles), en `HISTORY_22` de `tools/locales.py` + `welcome.html`, en la tabla del README y en el Historial de `CHROMEWEBSTORE.md` (notas del release).

- **OG del repositorio**: `store/og/og.py` → `social-preview-1280x640.png` (también encabeza el README). Imagen social, descripción, web y temas se ponen a mano en GitHub (el proxy de la nube no deja escribir la configuración): pasos en `store/og/LEEME.md`.

## Novedades al actualizar

- `onInstalled` con `reason: 'update'` (salvo desde la 1.x, que ve la bienvenida) abre `whatsnew/whatsnew.html?from=<anterior>` **en segundo plano** solo si alguna versión posterior a la instalada tiene notas en `tools/news.py`. Un parche sin notas no abre nada.
- **En cada versión con cambios visibles**, añade su entrada al principio de `NOTES` en `tools/news.py` (15 idiomas, uno o dos puntos breves) y ejecuta `python3 tools/locales.py`. Quien salta varias versiones ve todas las notas.
- La propia página tiene «No abrir esta página en las próximas actualizaciones» (`newsOff` en `chrome.storage.local`).

## Preferencias y decisiones del usuario

- Se descartó una versión «pro» o con marca de agua desbloqueada al valorar: **incentivar valoraciones está prohibido** en la tienda.
- La descripción dice que funciona en cualquier web (imprime el contenido principal). El usuario pidió **no cambiar** esa frase («no, el cambio no»).
- Cambios en la web gofiodesign.eu: siempre por PR en `GofioDesign/GofioDesign.github.io` (páginas de extensiones en ES/EN/DE/FR).

## Chrome Web Store: normas que ya nos han tumbado algo

- **Keyword stuffing («Yellow Argon»):** nada de listas de nombres de IAs ni de empresas. Como mucho una frase con ChatGPT, Claude o Gemini. Google (01-12-2026): **no más de 5 plataformas de IA** en la descripción; la lista completa, por enlace (README `#funciona-con`) o en una captura. Al reenviar, pegar la descripción en **todos** los idiomas: uno con el texto antiguo basta para otro rechazo.
- Descripción breve ≤ 132 caracteres **en cada idioma**; un idioma con 133 bloqueó el envío. La descripción larga, ≤ 16 000 por idioma.
- Datos procesados solo en el navegador no cuentan como «recogidos»: en privacidad no se marca ninguna categoría.

## Cómo probar

- Inyectar `extract.js` en una conversación real desde el Chrome del usuario y revisar el resultado.
  - Desde el navegador integrado de la app de Claude: `fetch` del extract.js de una rama en raw.githubusercontent.com y cargarlo como `<script src=blob:…>` (`window.__r = <archivo>`); `eval` lo bloquea la CSP. El panel tiene que estar **visible** (oculto no hay `requestAnimationFrame` y las listas virtuales no cargan).
- Vista de impresión y bienvenida: playwright con `/usr/bin/google-chrome` y un stub de `chrome.*` (i18n, storage, session).

## Entorno (sesiones en la nube de Claude)

- `git push` funciona con las credenciales de `add_repo`. **`gh` no tiene token válido** y **subir etiquetas falla** por el proxy. Los releases **no se crean a mano**: los publica el workflow Release al fusionar en main una versión nueva (o *Run workflow* en Actions).
- Las herramientas del navegador no abren `chrome://` ni la Chrome Web Store.

## Extensión hermana

**Dezombify** (https://github.com/GofioDesign/dezombify): feed solo de quien sigues en 9 redes sociales. Comparte el sistema de avisos (valoración y donación), el enlace a gofiodesign.eu y la bienvenida. Para traducirla a 15 idiomas, usa como modelo `tools/locales.py` de este repo.

## Ideas pendientes

- Probar a fondo los adaptadores de DeepSeek, Grok y Le Chat (y Perplexity con varios turnos).
