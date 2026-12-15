#!/usr/bin/env python3
"""Pausa o reanuda la fábrica o la publicación.

  pausa.py on | off | estado                   [--espacio RUTA]   la FÁBRICA: ninguna estación arranca
  pausa.py publicacion on | off | estado                          la PUBLICACIÓN: no sale ninguna página nueva
                                                                  ni se sube nada (data/PAUSA_PUBLICACION)
Con la pausa de la fábrica activa ninguna estación arranca (la que esté en marcha termina su pieza actual).
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "lib"))
import despacho  # noqa: E402
from fabrica_comun import Espacio, ahora  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("accion", nargs="+", help="on | off | estado  o  publicacion on | off | estado")
ap.add_argument("--espacio")
a = ap.parse_args()
acc = a.accion
if acc[0] == "publicacion":
    if len(acc) != 2 or acc[1] not in ("on", "off", "estado"):
        ap.error("uso: pausa.py publicacion on|off|estado")
    p = despacho.pausa_p()
    esp = Espacio(Path(a.espacio) if a.espacio else None)
    if acc[1] == "on":
        p.write_text(f"Publicación en pausa desde {ahora()}\n", encoding="utf-8")
        esp.log("panel", "aviso", "Publicación EN PAUSA: no sale ninguna página nueva")
    elif acc[1] == "off":
        p.unlink(missing_ok=True)
        esp.log("panel", "info", "Publicación reanudada")
    print("publicación en pausa" if p.exists() else "publicación en marcha")
    sys.exit(0)
if len(acc) != 1 or acc[0] not in ("on", "off", "estado"):
    ap.error("uso: pausa.py on|off|estado  o  pausa.py publicacion on|off|estado")
esp = Espacio(Path(a.espacio) if a.espacio else None)
if acc[0] == "on":
    esp.pausa_p.write_text("pausa\n")
    esp.log("panel", "aviso", "Fábrica PAUSADA")
elif acc[0] == "off":
    esp.pausa_p.unlink(missing_ok=True)
    esp.log("panel", "info", "Fábrica reanudada")
print("pausada" if esp.pausado() else "en marcha")
