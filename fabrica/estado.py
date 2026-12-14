#!/usr/bin/env python3
"""Recalcula y escribe estado.json y estado.js (lo que lee el panel fabrica/index.html) SIN ejecutar estaciones.

  .venv/bin/python fabrica/estado.py [--espacio RUTA]      (equivale a: ejecutar.py --estado)

Útil tras guardar data/publicadas.csv o data/visitas.csv, para que el dashboard se actualice sin lanzar la fábrica.
No aplica data/aprobaciones.json (eso lo hace la estación 7 al ejecutar la fábrica).
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "lib"))
from fabrica_comun import Espacio  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--espacio", help="directorio de trabajo (por defecto fabrica/)")
a = ap.parse_args()
esp = Espacio(Path(a.espacio) if a.espacio else None)
esp.refrescar_estado()
print(f"Estado actualizado: {esp.estado_p} y {esp.estado_js_p}")
