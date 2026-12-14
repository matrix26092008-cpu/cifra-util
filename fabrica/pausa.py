#!/usr/bin/env python3
"""Pausa o reanuda la fábrica:  pausa.py on | off | estado   [--espacio RUTA]

Con la pausa activa ninguna estación arranca (la que esté en marcha termina su pieza actual).
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "lib"))
from fabrica_comun import Espacio, leer_json  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("accion", choices=["on", "off", "estado"])
ap.add_argument("--espacio")
a = ap.parse_args()
esp = Espacio(Path(a.espacio) if a.espacio else None)
est = leer_json(esp.estado_p, None)
if a.accion == "on":
    esp.pausa_p.write_text("pausa\n")
    esp.log("panel", "aviso", "Fábrica PAUSADA")
elif a.accion == "off":
    esp.pausa_p.unlink(missing_ok=True)
    esp.log("panel", "info", "Fábrica reanudada")
print("pausada" if esp.pausado() else "en marcha")
