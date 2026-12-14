#!/usr/bin/env python3
"""Ejecuta la fábrica UNA vez, estación por estación (sin bucles). Se detiene si hay pausa o error.

  .venv/bin/python fabrica/ejecutar.py                 lote nuevo: estaciones 1 a 7
  .venv/bin/python fabrica/ejecutar.py --continuar     sigue el lote actual desde la estación 5
                                                       (tras escribir los textos encargados)
La estación 7 aplica tus decisiones de data/aprobaciones.json (aprobar / rechazar / pedir cambios).
  --estado           solo recalcula y escribe estado.json / estado.js (para el panel), sin ejecutar estaciones
                     (útil tras guardar data/aprobaciones.json, data/publicadas.csv o data/visitas.csv)
  --demanda RUTA     otro fichero de demanda (p. ej. fabrica/demo/demanda_demo.csv)
  --espacio RUTA     otro directorio de trabajo (el modo demo usa fabrica/demo/espacio)
  --descargar        la estación 4 vuelve a bajar los datos oficiales antes de validar
"""
import argparse
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
ESTACIONES = ["e1_radar", "e2_selector", "e3_brief", "e4_datos", "e5_construccion", "e6_calidad", "e7_empaquetado"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--continuar", action="store_true")
    ap.add_argument("--estado", action="store_true")
    ap.add_argument("--demanda")
    ap.add_argument("--espacio")
    ap.add_argument("--descargar", action="store_true")
    a = ap.parse_args()
    if a.estado:
        args = [sys.executable, str(AQUI / "estado.py")] + (["--espacio", a.espacio] if a.espacio else [])
        return subprocess.run(args).returncode
    lista = ESTACIONES[4:] if a.continuar else ESTACIONES
    for e in lista:
        args = [sys.executable, str(AQUI / "estaciones" / f"{e}.py")]
        if a.espacio:
            args += ["--espacio", a.espacio]
        if a.demanda and e == "e1_radar":
            args += ["--demanda", a.demanda]
        if a.descargar and e == "e4_datos":
            args.append("--descargar")
        r = subprocess.run(args)
        if r.returncode == 3:
            print("Fábrica en pausa. Quita la pausa con: .venv/bin/python fabrica/pausa.py off")
            return 3
        if r.returncode != 0:
            print(f"La estación {e} terminó con error ({r.returncode}). Se detiene la fábrica.")
            return r.returncode
    return 0


if __name__ == "__main__":
    sys.exit(main())
