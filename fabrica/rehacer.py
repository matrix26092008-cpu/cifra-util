#!/usr/bin/env python3
"""Devuelve páginas ya empaquetadas a la cola para RECONSTRUIRLAS (nueva plantilla, datos nuevos, fuente cambiada).

El texto redactado se conserva (no se marca como devuelto): si sigue valiendo para los datos actuales, la
fábrica lo reutiliza sin gastar IA; si los datos son de otro trimestre, la estación 5 encarga uno nuevo.
La página vieja SIGUE en la web hasta que la nueva pase el robot en verde y la sustituya.

  .venv/bin/python fabrica/rehacer.py --todas --motivo "Nueva plantilla SEO"
  .venv/bin/python fabrica/rehacer.py --slug precio-vivienda-municipio-adeje --motivo "..."
  .venv/bin/python fabrica/rehacer.py --periodo-distinto 2026T3 --motivo "Datos del 3.er trimestre"
       (solo las páginas cuyos datos no son de ese periodo: «pendiente de actualización»)
Después: .venv/bin/python fabrica/ejecutar.py
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "lib"))
from fabrica_comun import Espacio, ahora, escribir_json, leer_json  # noqa: E402


def main() -> int:
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--todas", action="store_true")
    g.add_argument("--slug", action="append")
    g.add_argument("--periodo-distinto")
    ap.add_argument("--motivo", required=True)
    ap.add_argument("--espacio")
    a = ap.parse_args()
    esp = Espacio(Path(a.espacio) if a.espacio else None)
    reg = esp.registro()
    elegir = []
    for r in reg:
        # empaquetadas (publicadas o listas) y las que aún esperan tu OK (aprobadas por el robot)
        if r.get("estado") not in ("empaquetada", "aprobada"):
            continue
        if a.slug and r["slug"] not in a.slug:
            continue
        if a.periodo_distinto and r.get("estado") == "empaquetada":
            ficha = leer_json(esp.listas / r["slug"] / "ficha.json", {})
            if ficha.get("periodo_datos") == a.periodo_distinto:
                continue
        elegir.append(r)
    t = ahora()
    cola = {c["tema"]: c for c in leer_json(esp.cola_p, [])}
    ids = set()
    for r in elegir:
        com = {"fecha": t, "decision": "rehacer", "comentario": f"Reconstrucción: {a.motivo}"}
        cola[r["tema"]] = {"tema": r["tema"], "categoria": r["categoria"], "slug": r["slug"], "titulo": r.get("titulo"),
                           "comentarios_usuario": [com], "textos_devueltos": [], "devuelta_el": t}
        ids.add(r["id"])
    escribir_json(esp.cola_p, list(cola.values()))
    for r in reg:
        if r["id"] in ids:
            r["estado"] = "devuelta"
            r.setdefault("historial", []).append({"fecha": t, "evento": "rehacer", "motivo": a.motivo,
                                                  "nota": "la página publicada sigue hasta que la nueva salga en verde"})
    escribir_json(esp.registro_p, reg)
    for lote in esp.lotes():
        piezas = esp.piezas(lote)
        quedan = [p for p in piezas if p["id"] not in ids]
        if len(quedan) != len(piezas):
            escribir_json(esp.trabajo / lote / "piezas.json", quedan)
    esp.refrescar_estado()
    print(f"{len(elegir)} páginas devueltas a la cola para reconstruir ({a.motivo}). Ahora: .venv/bin/python fabrica/ejecutar.py")
    return 0


if __name__ == "__main__":
    sys.exit(main())
