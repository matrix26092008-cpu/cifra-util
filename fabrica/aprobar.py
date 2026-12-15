#!/usr/bin/env python3
"""Tus decisiones sobre las páginas que esperan tu OK (modo «aprobacion»: «manual»).

  aprobar.py lista                                   qué espera tu OK (slug, semáforo, título)
  aprobar.py aprobar --todas | SLUG [SLUG...]        apruebas (solo verdes y ámbar; nunca rojas)
  aprobar.py rechazar SLUG [...] --comentario "..."  el tema vuelve a la cola
  aprobar.py cambios  SLUG [...] --comentario "..."  vuelve a la cola y el comentario va al próximo encargo

Escribe las decisiones en data/aprobaciones.json (el mismo formato que exporta el panel) y ejecuta la
estación 7, que empaqueta lo aprobado en listas_para_publicar/. NO publica: después, scripts/publicar.py.
Solo lo usa el titular (o Claude cuando el titular lo pide en el chat). El turno automático NO lo usa.
"""
import argparse
import datetime as dt
import json
import subprocess
import sys
from pathlib import Path

FAB = Path(__file__).resolve().parent
sys.path.insert(0, str(FAB / "lib"))
from fabrica_comun import Espacio, escribir_json, leer_json  # noqa: E402


def pendientes(esp) -> list[dict]:
    return [dict(p, _lote=lote) for lote in esp.lotes() for p in esp.piezas(lote)
            if p.get("estado") == "aprobada" and p.get("semaforo") in ("verde", "ambar")]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("accion", choices=["lista", "aprobar", "rechazar", "cambios"])
    ap.add_argument("slugs", nargs="*")
    ap.add_argument("--todas", action="store_true", help="todas las que esperan tu OK (solo con «aprobar»)")
    ap.add_argument("--comentario", default="")
    ap.add_argument("--espacio")
    a = ap.parse_args()
    esp = Espacio(Path(a.espacio) if a.espacio else None)
    pend = pendientes(esp)
    if a.accion == "lista":
        for p in pend:
            print(f"{p['semaforo']:6} {p['slug']}  ·  {p.get('titulo', '')}")
        print(f"{len(pend)} páginas esperan tu OK")
        return 0
    if a.todas and a.accion != "aprobar":
        ap.error("--todas solo vale para «aprobar»")
    if a.accion in ("rechazar", "cambios") and not a.comentario.strip():
        ap.error("di el motivo con --comentario")
    if not a.todas and not a.slugs:
        ap.error("indica los slugs o --todas")
    por_slug = {p["slug"]: p for p in pend}
    elegidas = pend if a.todas else []
    if not a.todas:
        faltan = [s for s in a.slugs if s not in por_slug]
        if faltan:
            print("No esperan tu OK (no existen, son rojas o ya están decididas): " + ", ".join(faltan))
            return 1
        elegidas = [por_slug[s] for s in a.slugs]
    if not elegidas:
        print("No hay nada esperando tu OK.")
        return 0
    ahora = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    ruta = esp.aprobaciones_p
    doc = leer_json(ruta, None) if ruta.exists() else None
    if not isinstance(doc, dict) or doc.get("version") != 1 or doc.get("demo"):
        doc = {"version": 1, "decisiones": []}
    doc["generado"] = ahora
    com = a.comentario.strip() or "OK del titular tras revisar la página"
    for p in elegidas:
        doc["decisiones"].append({"id": p["id"], "slug": p["slug"], "lote": p["_lote"], "titulo": p.get("titulo", ""),
                                  "decision": a.accion, "comentario": com, "fecha": ahora})
    ruta.parent.mkdir(parents=True, exist_ok=True)
    escribir_json(ruta, doc)
    print(f"{len(elegidas)} decisiones «{a.accion}» anotadas en {ruta.name}")
    cmd = [sys.executable, str(FAB / "estaciones" / "e7_empaquetado.py")]
    if a.espacio:
        cmd += ["--espacio", a.espacio]
    return subprocess.call(cmd)


if __name__ == "__main__":
    sys.exit(main())
