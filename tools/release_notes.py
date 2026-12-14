#!/usr/bin/env python3
"""Notas del release: la fila de la versión en el «Historial» de CHROMEWEBSTORE.md.

Uso: python3 tools/release_notes.py 2.1.0 > notas.md
"""
import pathlib
import sys

version = sys.argv[1]
root = pathlib.Path(__file__).resolve().parent.parent
notes = []
for line in (root / "CHROMEWEBSTORE.md").read_text(encoding="utf-8").splitlines():
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    if len(cells) >= 3 and cells[0] == version:
        notes.append(cells[2])

out = [f"## IA → PDF · MD · IA {version}", ""]
out += [f"- {n}" for n in notes] or ["- (Sin notas en el historial de CHROMEWEBSTORE.md.)"]
out += [
    "",
    f"**Descarga:** `ia-pdf-md-ia-{version}.zip` (abajo, en *Assets*). "
    "Es el paquete para la Chrome Web Store; para instalarlo a mano, descomprímelo y "
    "cárgalo en `chrome://extensions` con el modo de desarrollador.",
    "",
    f"**Firefox:** `ia-pdf-md-ia-{version}-firefox.zip`, el paquete para addons.mozilla.org "
    "(para probarlo: `about:debugging` → *Cargar complemento temporal*; ver FIREFOX.md).",
]
print("\n".join(out))
