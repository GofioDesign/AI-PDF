# IA → PDF · MD · IA

![IA → PDF · MD · IA: guarda tus chats con IA en PDF o Markdown, o pásalos a otra IA](store/og/social-preview-1280x640.png)

Extensión de Chrome para **imprimir o guardar en PDF o Markdown tus conversaciones con una IA**, o **pasarlas a otra IA**, en una vista limpia: sin menús, botones ni barras laterales, con el código resaltado, tablas, fórmulas, imágenes y enlaces.

[**Instalar desde la Chrome Web Store**](https://chromewebstore.google.com/detail/debjfadjodahfmiabgdclllhgoggaiap) · [Descargar el zip](https://github.com/GofioDesign/IA-PDF.MD.IA/releases/latest) · [Política de privacidad](PRIVACY.md)

![Vista limpia de un chat, lista para imprimir o guardar en PDF, Markdown o .zip](store/chrome/vista/es/01-vista.png)

[Más capturas, en 15 idiomas](store/chrome/vista/)

> *In English:* AI → PDF · MD · AI is a Chrome extension that turns an AI chat (ChatGPT, Claude, Gemini and more) into a clean page you can print, save as PDF, Markdown or .zip, or pass to another AI to carry on. Everything runs locally in your browser. Available in 15 languages.

## Funciona con

| Sitio | Estado |
|---|---|
| **ChatGPT** (chatgpt.com) | ✅ Probado |
| **Claude** (claude.ai) | ✅ Probado, incluidas conversaciones largas y **artefactos** (ver abajo) |
| **Gemini** (gemini.google.com) | ✅ Probado |
| **Copilot** (copilot.com, copilot.cloud.microsoft, m365.cloud.microsoft/chat) | ✅ Probado, incluidas conversaciones largas |
| **Perplexity** (perplexity.ai) | 🟢 Probado con conversaciones cortas |
| DeepSeek (chat.deepseek.com), Grok (grok.com) y Le Chat (chat.mistral.ai) | 🟡 Adaptador incluido, pendiente de probar a fondo |
| Webs con mensajes marcados con `data-message-author-role` | Adaptador genérico |
| Cualquier otra web | Imprime el contenido principal de la página |

Si tienes **texto seleccionado**, imprime solo la selección, en cualquier web.

### Artefactos de Claude

Si tienes un artefacto **abierto** en el panel lateral (o en su propia página), la vista de impresión ofrece el botón **«Incluir el artefacto»**. La primera vez Chrome pide permiso para leer `*.claudeusercontent.com`, que es donde Claude muestra los artefactos; es un permiso opcional y solo se pide si lo usas. Los diseños de varias páginas salen con una hoja por página. Los artefactos del panel antiguo se incluyen sin permisos extra.

## Cómo se usa

Al instalarla se abre una pantalla de bienvenida que explica estos pasos.

1. **Fija la extensión**: icono de la pieza de puzle de Chrome → chincheta junto a «IA → PDF · MD · IA».
2. Abre la conversación.
3. Pulsa el icono de la extensión o usa **Alt+Shift+P**.
4. Se abre una pestaña al lado con la vista limpia. Ahí puedes:
   - editar el título (haz clic sobre él),
   - ocultar tus mensajes y dejar solo las respuestas,
   - quitar las etiquetas de quién habla,
   - activar el modo compacto, cambiar el tamaño de letra o ver la página en tema oscuro,
   - quitar el crédito «Generado con IA → PDF · MD · IA · gofiodesign.eu» del pie (activado por defecto).
5. Pulsa **Imprimir / Guardar PDF** y elige «Guardar como PDF» como destino. O guárdalo en Markdown con **Descargar .md**, o cópialo con **Copiar Markdown** para pegarlo en otra IA o en tus notas (con las mismas opciones: tus mensajes, quién habla, título y crédito).

La extensión recorre la conversación entera antes de imprimir, así que también funciona con chats largos que la web carga a trozos, y luego te devuelve al punto donde estabas. Si no encuentra mensajes, el icono muestra un «!» rojo durante unos segundos.

Las opciones se recuerdan para la próxima vez.

## Pasar el chat a otra IA o a otro modo

1. Elige **«Mis IAs»** en la bienvenida o en las opciones de la extensión (clic derecho en el icono → *Opciones*). Al marcar una, Chrome pide permiso solo para su web.
2. En la vista limpia aparece **«Pasar a:»** con un botón por cada IA marcada. Codex y Claude Code están en «Otro modo».
3. Al pulsarlo se copia el chat, se abre esa IA (en pestaña nueva o en la que ya tengas abierta) y aparece el botón **«Pegar aquí el chat»** sobre su cuadro de texto.
4. Ese botón adjunta el chat como **archivo .md limpio** y escribe una instrucción en el cuadro («Te paso una conversación que tuve con…»). **No envía nada**: lo revisas y lo envías tú. Si la web no acepta archivos, va como texto; y si no diste permiso, pega con Ctrl+V.

## Roadmap

- Elegir qué parte del chat pasar (por ejemplo, solo los últimos mensajes).
- Pasar un resumen corto en vez del chat entero, para conversaciones muy largas.
- Devolver la respuesta a la IA de origen con un clic.
- Probar a fondo DeepSeek, Grok y Le Chat, y Perplexity con conversaciones largas.

¿Tienes una idea? [Abre un issue](https://github.com/GofioDesign/IA-PDF.MD.IA/issues).

## Historial de versiones

| Versión | Mejoras |
|---|---|
| 2.2.0 | Pasar el chat a otra IA o a otro modo (Codex, Claude Code) como archivo .md, con «Mis IAs» en las opciones y en la bienvenida. Bienvenida nueva. |
| 2.1.3 | Exportar a Markdown (descargar o copiar). ChatGPT: conversación completa también en los modos Work y Codex. |
| 2.1.2 | Perplexity: sin respuestas repetidas e incluye tu pregunta. |
| 2.1.1 | Copilot en su nueva web, también con conversaciones largas. |
| 2.1.0 | Claude: incluye los artefactos. |
| 2.0.0 | Nuevo nombre «IA → PDF»: cualquier IA y cualquier web, 15 idiomas, opciones de vista. |
| 1.5.1 | Versión anterior, solo para ChatGPT. |

El detalle de cada versión está en el [historial de CHROMEWEBSTORE.md](CHROMEWEBSTORE.md#historial) y en los [releases](https://github.com/GofioDesign/IA-PDF.MD.IA/releases).

## Idiomas

15 idiomas: español, inglés, francés, alemán, italiano, portugués (Brasil y Portugal), neerlandés, polaco, turco, ruso, japonés, coreano y chino (simplificado y tradicional). Chrome elige el tuyo automáticamente.

## Privacidad

No recoge, envía ni guarda ningún dato fuera de tu navegador. Solo lee la pestaña en el momento en que pulsas el icono (permiso `activeTab`). Los permisos sobre otras webs son opcionales y solo se piden si los usas: los artefactos de Claude y las IAs que marques en «Mis IAs», donde el chat solo llega si tú lo pegas y lo envías. Consulta la [política de privacidad](PRIVACY.md).

## Instalación

**Desde la Chrome Web Store (recomendado):** [IA → PDF · MD · IA](https://chromewebstore.google.com/detail/debjfadjodahfmiabgdclllhgoggaiap). Se actualiza sola.

**A mano, desde el zip:**

1. Descarga `ai-pdf-<versión>.zip` de [la última versión](https://github.com/GofioDesign/IA-PDF.MD.IA/releases/latest) y descomprímelo en una carpeta.
2. Abre `chrome://extensions` y activa el **Modo de desarrollador**.
3. Pulsa **Cargar descomprimida** y elige esa carpeta (o la carpeta `extension` si clonaste el repositorio).

Instalada así no se actualiza sola: repite los pasos con cada versión nueva.

## Si una IA deja de funcionar

Las webs de IA cambian a menudo. Si en alguna sale vacío o mal, abre un [issue](https://github.com/GofioDesign/IA-PDF.MD.IA/issues) con el nombre del sitio y, si puedes, una captura.

## Para desarrolladores

```
extension/
  manifest.json   Manifest V3: activeTab + scripting + storage; atajo Alt+Shift+P
  background.js   inyecta extract.js en la pestaña y abre la vista de impresión
  extract.js      adaptadores por sitio (ADAPTERS), recorrido de la conversación y limpieza
  frames.js       lectura de los artefactos de Claude
  print/          vista de impresión (saneado del HTML, opciones, avisos)
  welcome/        pantalla de bienvenida
  lib/            highlight.js y marked
  _locales/       15 idiomas (generados, no editar a mano)
tools/            locales.py (textos de los 15 idiomas), descripciones de la tienda, notas del release
store/            capturas y descripciones para la Chrome Web Store
```

- **Añadir o arreglar un sitio:** cada adaptador de `extension/extract.js` define `match` (dominio), `selector` (nodos de mensaje), `role(el)` (`user` o `assistant`) y, si hace falta, `content`, `title`, `key`, `order` o `step`.
- **Cambiar un texto:** edítalo en `tools/locales.py` y ejecuta `python3 tools/locales.py`, que regenera `extension/_locales/`.
- **Generar el zip en local:** `./build.sh` → `dist/ai-pdf-<versión>.zip`.

### Publicar una versión nueva

Los releases son automáticos:

1. Sube `"version"` en `extension/manifest.json` y añade la fila de esa versión al *Historial* de [`CHROMEWEBSTORE.md`](CHROMEWEBSTORE.md); será la nota del release.
2. Fusiona en `main`. El workflow **Release** ([`.github/workflows/release.yml`](.github/workflows/release.yml)) genera el zip y publica el release `v<versión>` con el zip adjunto. Si ese release ya existe, no hace nada.
3. Sube el zip del release a la Chrome Web Store (elemento existente → *Package → Upload new package*).

También se puede lanzar a mano en *Actions → Release → Run workflow*.

## Apoya el proyecto

IA → PDF · MD · IA es gratis y de código abierto. Si te resulta útil, una valoración en la [Chrome Web Store](https://chromewebstore.google.com/detail/debjfadjodahfmiabgdclllhgoggaiap) ayuda a que otras personas la encuentren. También puedes ver [más extensiones de Gofio Design](https://gofiodesign.eu/extensiones.html) o [invitar a un café](https://paypal.me/gofiodesign).

## Créditos

Resaltado de código con [highlight.js](https://highlightjs.org/) (licencia BSD-3-Clause).
Markdown de los artefactos con [marked](https://marked.js.org/) (licencia MIT).

## Licencia

[MIT](LICENSE) © Gofio Design
