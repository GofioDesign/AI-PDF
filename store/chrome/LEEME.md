# Imágenes de la Chrome Web Store (2.2.10, «IA → PDF · MD · IA»)

Todas en PNG de 24 bits sin canal alfa, como pide la tienda. Las hizo el usuario el 13-12-2026.

| Archivo / carpeta | Tamaño | Uso |
|---|---|---|
| `promo-440x280.png` | 440×280 | Imagen promocional pequeña (obligatoria). Sin texto: vale para los 15 idiomas. |
| `marquesina-1400x560.png` | 1400×560 | Tarjeta de marquesina (opcional). Universal. |
| `interfaz/es/`, `interfaz/en/` | 1280×800 | Capturas de la interfaz real con chats de ejemplo: 01 vista de impresión, 02 «Mis IAs», 03 tema oscuro con código, 04 elegir destino, 05 «Pegar aquí el chat». |
| `capturas/<idioma>/01-05.png` | 1280×800 | Ilustraciones con titular localizado en los 15 idiomas (01 traspaso, 02 PDF, 03 Markdown, 04 selección, 05 artefactos de Claude). |
| `ilustraciones/universal/` | 1280×800 | Las mismas ilustraciones sin texto. |
| `ilustraciones/es/` | 1280×800 | Versión anterior de las ilustraciones en español. |
| `vista/<idioma>/01-05.png` | 1280×800 | **2.2.10** (con «Índice» y «Compártela»). Vista real de la extensión en cada uno de los 15 idiomas (`node tools/screens/shots.js`): 01 vista limpia, 02 tema oscuro con código, 03 «Mis IAs», 04 hilos de Claude Code, 05 otras ramas. Cada carpeta tiene su `README.md`, que es la página «Ver capturas» enlazada desde la descripción de ese idioma (`python3 tools/screens/pages.py`). |
| `fuentes/` | — | Capturas de partida (p. ej. el chat del modo oscuro). |
| `../bienvenida/<es|en>/` | 1280×800 | Pantallas de la bienvenida (`node tools/screens/welcome.js`). Para el README y para compartir; no se suben a la tienda. |
| `../ejemplo.pdf` | A4 | PDF de ejemplo de la vista limpia (lo genera `shots.js` junto con `vista/es/`). |
| `../screenshot-1.png` | 1280×800 | Mosaico anterior (13-12-2026) con el nombre e icono nuevos. Nombra 8 IAs: solo vale como captura, nunca en el texto de la ficha. |

La tienda admite hasta 5 capturas por idioma. Las del idioma predeterminado (español) se usan en los idiomas que no tengan las suyas.

## Qué subir (5 capturas por idioma + promo y marquesina)

Propuesta desde la 2.2.8 (vigente en la 2.2.10): todas en el idioma de la ficha, con la interfaz real.

| Orden | Archivo |
|---|---|
| 1 | `capturas/<idioma>/01.png`: continúa el chat en otra IA (ilustración) |
| 2 | `vista/<idioma>/01-vista.png`: vista limpia con PDF, .md y .zip |
| 3 | `vista/<idioma>/03-mis-ias.png`: «Mis IAs» y «Pasar a» |
| 4 | `vista/<idioma>/04-hilos.png`: hilos de Claude Code |
| 5 | `vista/<idioma>/02-oscuro.png`: tema oscuro con código |

`vista/<idioma>/05-ramas.png` y el resto quedan en la página «Ver capturas» de cada idioma. Más `promo-440x280.png` (obligatoria) y `marquesina-1400x560.png` (opcional), iguales en todos los idiomas.

La propuesta anterior (2.2.5) usaba `interfaz/es/` en español y `interfaz/en/` en los otros 14 idiomas.
