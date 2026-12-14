#!/usr/bin/env bash
# Comprobación completa SIN red: valida datos, construye el sitio y pasa los tests.
# Para actualizar datos antes: .venv/bin/python scripts/descargar.py && .venv/bin/python scripts/procesar_vivienda.py
set -euo pipefail
cd "$(dirname "$0")"
PY=.venv/bin/python
echo "== 1/4 Validar metadatos de las cifras";  $PY scripts/validar_datos.py
echo "== 2/4 Construir sitio";                  $PY scripts/construir.py
echo "== 3/4 Tests de datos (Python)";          $PY -m unittest discover -s tests
echo "== 4/4 Tests de cálculo (Node)";          node --test tests/*.test.js
echo "TODO OK"
