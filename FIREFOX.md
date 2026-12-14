# Firefox (addons.mozilla.org) — IA → PDF · MD · IA

> Desde la 2.3.0. Misma carpeta `extension/` que Chrome; `tools/firefox.py` (lo llama `./build.sh`) genera
> `dist/ia-pdf-md-ia-<versión>-firefox.zip`, que el workflow **Release** adjunta a cada release junto al de Chrome.
> Ficha y normas de Chrome: [CHROMEWEBSTORE.md](CHROMEWEBSTORE.md).

## Qué cambia en Firefox

| Chrome | Firefox | Dónde |
|---|---|---|
| `background.service_worker` + `importScripts('targets.js')` | `background.scripts: [targets.js, background.js]` (página de fondo) | manifest de Firefox; `background.js` solo llama a `importScripts` si existe |
| `sidePanel` (permiso y `side_panel`) | `sidebar_action` (barra lateral, sin permiso; `open_at_install: false`) | `openPanel` en background.js, bienvenida (paso 2) y panel (`options.js`) usan `browser.sidebarAction` si no hay `chrome.sidePanel` |
| Fijar con la chincheta | `action.default_area: navbar`: Firefox la deja ya en la barra | texto `step1Text` propio |
| Chrome Web Store | `https://addons.mozilla.org/firefox/addon/ia-pdf-md-ia/` | `share.js` (Compártela) y `print.js` (valorar), según `moz-extension:` |
| Páginas protegidas: `chrome://`, la tienda | además `about:`, `moz-extension:`, `resource:`, addons.mozilla.org, accounts.firefox.com, support.mozilla.org | `isRestricted` en background.js |
| Textos que dicen «Chrome» | «Firefox»; `reviewText` y `permNote` propios (el diálogo de permisos de Firefox no resalta «Denegar») | `FX` en `tools/firefox.py` (15 idiomas) |
| — | `browser_specific_settings.gecko`: id `ia-pdf-md-ia@gofiodesign.eu`, `strict_min_version: 140.0`, `data_collection_permissions: { required: ["none"] }` | manifest de Firefox |

Lo demás funciona igual en Firefox ≥ 140: `activeTab`, `scripting` (con promesas como resultado), `storage.session` (10 MB),
permisos de host opcionales, `fetch` del content script con la sesión de la web (Firefox lo hace como la página desde la 101),
`window.print()` en la vista, portapapeles, `OffscreenCanvas` → WebP y el atajo Alt+Shift+P.

**El id `ia-pdf-md-ia@gofiodesign.eu` no se puede cambiar nunca**: AMO identifica la extensión por él.
Solo Firefox de escritorio: la barra lateral no existe en Android.

## Probarla en tu Firefox (antes de subirla)

1. Descarga `ia-pdf-md-ia-<versión>-firefox.zip` del [release](https://github.com/GofioDesign/IA-PDF.MD.IA/releases/latest) (o `./build.sh` → `dist/firefox/`).
2. Abre `about:debugging#/runtime/this-firefox` → **Cargar complemento temporal…** → elige el zip (o `manifest.json` de `dist/firefox/`).
3. Comprueba: bienvenida (paso 1 «¡Hecho!», paso 2 abre la barra lateral y «Confirmar» pasa de pantalla), icono en un chat de ChatGPT/Claude/Gemini → vista → Imprimir / .md / .zip, «Mis IAs» (permiso) y «Pasar a», icono en `about:addons` → barra lateral con la nota.
4. Firefox quita el complemento temporal al cerrarse.

Comprobación automática (también la hace el workflow): `npx web-ext lint --source-dir dist/firefox` → 0 errores.
Los avisos que quedan son esperados: llamadas a `chrome.sidePanel` y `onUserSettingsChanged` (protegidas, solo se usan en Chrome),
`innerHTML` en un `<template>` inerte (extract.js) y en highlight.js.

## Subirla a AMO (primera vez)

1. Entra en <https://addons.mozilla.org/developers/> con una cuenta de Mozilla y pulsa **Enviar un complemento nuevo** (*Submit a New Add-on*).
2. **Dónde se distribuye:** *En este sitio* (listado en addons.mozilla.org).
3. **Sube** `ia-pdf-md-ia-<versión>-firefox.zip`. Plataformas: solo **Firefox** (desmarca Android).
4. **¿Código fuente?** *No*. Todo el código es legible tal cual; las dos librerías minificadas son versiones oficiales sin tocar
   (ver «Notas para el revisor»).
5. **Ficha** (en español; añade los demás idiomas con *Gestionar ficha → idioma*):
   - **Nombre:** sale del manifest («IA → PDF · MD · IA», traducido).
   - **URL (slug):** `ia-pdf-md-ia` — es la que usan «Compártela» y «Valorar». Si AMO no la deja, cambia la URL en `extension/share.js` y `extension/print/print.js`.
   - **Resumen** (≤ 250 caracteres): el `extDescription` de cada idioma (ya ≤ 132), por ejemplo
     `Guarda tus chats de ChatGPT, Claude o Gemini en PDF o Markdown, con código e imágenes, o pásalos a otra IA para seguir allí.`
   - **Descripción:** `store/descripciones/<idioma>.txt` (las mismas que Chrome; no nombran el navegador).
   - **Categorías:** las que mejor encajen (AMO no tiene «Productividad»; p. ej. *Other*).
   - **Página de inicio:** https://github.com/GofioDesign/IA-PDF.MD.IA · **Soporte:** https://github.com/GofioDesign/IA-PDF.MD.IA/issues
   - **Licencia:** la del repositorio (ver `LICENSE`).
   - **Política de privacidad:** pega el texto de `PRIVACY.md` (AMO la pide como texto).
   - **Imágenes:** icono `extension/icons/icon-128.png`; capturas `store/chrome/vista/<idioma>/` (AMO admite hasta 1280×800; valen las de Chrome).
6. **Notas para el revisor** (en inglés), pega esto:

```
No build step: the code in the zip is the source (https://github.com/GofioDesign/IA-PDF.MD.IA, folder extension/; the Firefox manifest and locale strings are generated by tools/firefox.py).
Third-party libraries, unmodified official builds: lib/highlight.min.js = highlight.js 11.12.0 (BSD-3-Clause), lib/marked.min.js = marked 15.0.12 (MIT). lib/zip.js is our own (stored zip, no compression).
How to test: open a conversation on chatgpt.com, claude.ai or gemini.google.com (or any article page), click the toolbar icon (activeTab). A tab opens with a clean, printable view of the chat.
All host permissions are optional and requested only after a user action ("Include the artifact" for *.claudeusercontent.com; ticking an AI in "My AIs" for that AI's site). No data is collected or transmitted: data_collection_permissions = none.
References to chrome.sidePanel and action.onUserSettingsChanged are feature-detected and only used in Chrome; Firefox uses sidebarAction.
```

7. Envía. La revisión de AMO suele tardar de horas a unos días; las versiones siguientes se suben desde
   *Mis complementos → IA → PDF · MD · IA → Subir una versión nueva* con el zip `-firefox` del release.

## Normas de la ficha (las mismas que en Chrome)

- **No más de 5 IAs nombradas** en resumen y descripción; nada de listas de nombres de IAs o empresas. La lista completa, por enlace (README `#funciona-con`). Las descripciones de `store/descripciones/` ya cumplen (solo ChatGPT, Claude y Gemini).
- Funciones aún sin probar a fondo, con «(en pruebas)» (ya lo llevan las descripciones).
- Privacidad: la extensión no recoge datos → `data_collection_permissions: none` en el manifest; no marques ninguna categoría de datos.

## Historial en AMO

| Versión | Fecha | Estado |
|---|---|---|
| 2.3.0 | 2026-12-14 | Preparada, pendiente de enviar (primera versión en AMO) |
