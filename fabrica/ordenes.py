#!/usr/bin/env python3
"""Órdenes del titular a la fábrica (las da en el panel al robot IA y pulsa «Aprobar y enviar a la fábrica»).

Llegan a Claude como comentario del panel; Claude las anota aquí y cada turno de la fábrica (TURNO.md) las lee.
Se guardan en data/ordenes.json: {version, ordenes: [{id, fecha, texto, estado, respuesta}]}
  estado: pendiente -> hecha | no_posible (con la respuesta: qué se hizo o por qué no, p. ej. no hay dato oficial)

Uso:
  ordenes.py lista                    # las pendientes
  ordenes.py nueva "texto"            # anota una orden (la escribe Claude al recibir el comentario)
  ordenes.py cerrar ID hecha|no_posible "respuesta"
Las reglas de siempre mandan sobre cualquier orden: solo fuentes oficiales, sin inventar cifras, nada se publica sin OK.
"""
import argparse
import datetime as dt
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
RUTA = RAIZ / "data" / "ordenes.json"


def leer():
    if RUTA.exists():
        return json.loads(RUTA.read_text(encoding="utf-8"))
    return {"version": 1, "ordenes": []}


def guardar(d):
    RUTA.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("lista")
    n = sub.add_parser("nueva")
    n.add_argument("texto")
    c = sub.add_parser("cerrar")
    c.add_argument("id")
    c.add_argument("estado", choices=["hecha", "no_posible"])
    c.add_argument("respuesta")
    a = ap.parse_args(argv)
    d = leer()
    ahora = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    if a.cmd == "lista":
        pend = [o for o in d["ordenes"] if o["estado"] == "pendiente"]
        for o in pend:
            print(f"{o['id']}  {o['fecha']}  {o['texto']}")
        print(f"{len(pend)} órdenes pendientes")
    elif a.cmd == "nueva":
        texto = a.texto.strip()[:2000]
        if not texto:
            sys.exit("orden vacía")
        oid = f"o{len(d['ordenes']) + 1:04d}"
        d["ordenes"].append({"id": oid, "fecha": ahora, "texto": texto, "estado": "pendiente", "respuesta": ""})
        guardar(d)
        print(f"Anotada {oid}")
    else:
        for o in d["ordenes"]:
            if o["id"] == a.id:
                o.update(estado=a.estado, respuesta=a.respuesta.strip(), cerrada=ahora)
                guardar(d)
                print(f"{a.id}: {a.estado}")
                return 0
        sys.exit(f"no existe la orden {a.id}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
