# Imágenes de la Chrome Web Store (2.2.5, «IA → PDF · MD · IA»)

Todas en PNG de 24 bits sin canal alfa, como pide la tienda. Las hizo el usuario el 13-12-2026.

| Archivo / carpeta | Tamaño | Uso |
|---|---|---|
| `promo-440x280.png` | 440×280 | Imagen promocional pequeña (obligatoria). Sin texto: vale para los 15 idiomas. |
| `marquesina-1400x560.png` | 1400×560 | Tarjeta de marquesina (opcional). Universal. |
| `interfaz/es/`, `interfaz/en/` | 1280×800 | Capturas de la interfaz real con chats de ejemplo: 01 vista de impresión, 02 «Mis IAs», 03 tema oscuro con código, 04 elegir destino, 05 «Pegar aquí el chat». |
| `capturas/<idioma>/01-05.png` | 1280×800 | Ilustraciones con titular localizado en los 15 idiomas (01 traspaso, 02 PDF, 03 Markdown, 04 selección, 05 artefactos de Claude). |
| `ilustraciones/universal/` | 1280×800 | Las mismas ilustraciones sin texto. |
| `ilustraciones/es/` | 1280×800 | Versión anterior de las ilustraciones en español. |
| `fuentes/` | — | Capturas de partida (p. ej. el chat del modo oscuro). |

La tienda admite hasta 5 capturas por idioma. Las del idioma predeterminado (español) se usan en los idiomas que no tengan las suyas.

## Qué subir (5 capturas por idioma + promo y marquesina)

Propuesta (mezcla de ilustración localizada e interfaz real). En español, la interfaz de `interfaz/es/`; en los otros 14 idiomas, la de `interfaz/en/`:

| Orden | Archivo |
|---|---|
| 1 | `capturas/<idioma>/01.png` — continúa el chat en otra IA |
| 2 | `interfaz/es/01-Tenerife.png` · `interfaz/en/01.png` — vista limpia |
| 3 | `interfaz/es/02-Mis-IAs.png` · `interfaz/en/02.png` — «Mis IAs» |
| 4 | `interfaz/es/05-Pegar.png` · `interfaz/en/05.png` — «Pegar aquí el chat» |
| 5 | `capturas/<idioma>/02.png` — guarda en PDF |

Más `promo-440x280.png` (obligatoria) y `marquesina-1400x560.png` (opcional), iguales en todos los idiomas.
