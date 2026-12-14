#!/usr/bin/env bash
# Genera los zips para las tiendas:
#   dist/ia-pdf-md-ia-<versión>.zip          Chrome Web Store
#   dist/ia-pdf-md-ia-<versión>-firefox.zip  addons.mozilla.org (tools/firefox.py; ver FIREFOX.md)
set -euo pipefail
cd "$(dirname "$0")"
VERSION=$(python3 -c "import json;print(json.load(open('extension/manifest.json'))['version'])")
mkdir -p dist
OUT="dist/ia-pdf-md-ia-$VERSION.zip"
rm -f "$OUT"
(cd extension && zip -rq "../$OUT" . -x '.*')
echo "Creado $OUT"
python3 tools/firefox.py
