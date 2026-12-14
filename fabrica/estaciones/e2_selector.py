#!/usr/bin/env python3
"""Estación 2 · Selector.

Ordena los temas del radar por demanda y elige los siguientes, respetando:
  - máximo `max_paginas_dia` páginas nuevas al día (contando lo ya seleccionado hoy en otros lotes);
  - máximo `max_fraccion_categoria` de las páginas nuevas del día en una misma categoría
    (con 5 al día y 40 % -> como mucho 2 por categoría y día);
  - no repite temas ya aprobados/empaquetados ni en espera de redacción;
  - no gasta cupo en temas bloqueados (pensiones/impuestos sin fórmula verificada o sin datos).
Salida: trabajo/<lote>/piezas.json (piezas en_proceso) y seleccion.json (razones de cada descarte).
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "lib"))
from catalogo import catalogo  # noqa: E402
from fabrica_comun import FABRICA, RAIZ, arrancar, escribir_json, hoy, leer_json  # noqa: E402

ESTADOS_QUE_CUENTAN = ("en_proceso", "esperando_redaccion", "aprobada", "empaquetada")


def bloqueo(tema):
    """Motivo por el que un tema no se puede producir hoy (no gasta cupo), o None."""
    if tema["categoria"] == "vivienda":
        return None
    reg = leer_json(FABRICA / "formulas_verificadas.json", {"formulas": []})["formulas"]
    if not any(f.get("id") == tema.get("requiere_formula") for f in reg):
        return f"bloqueado: la fórmula «{tema.get('requiere_formula')}» no está verificada contra BOE/AEAT"
    faltan = [x for x in tema.get("requiere_datos", []) if not (RAIZ / "data" / x).exists()]
    if faltan:
        return "bloqueado: faltan datos oficiales (" + ", ".join(faltan) + ")"
    return None


def seleccionar(candidatos, registro, max_dia, max_frac, fecha, temas=None):
    hoy_reg = [r for r in registro if r.get("fecha") == fecha and r["estado"] in ESTADOS_QUE_CUENTAN]
    ocupados = {r["tema"] for r in registro if r["estado"] in ESTADOS_QUE_CUENTAN}
    por_cat = {}
    for r in hoy_reg:
        por_cat[r["categoria"]] = por_cat.get(r["categoria"], 0) + 1
    max_cat = math.floor(max_dia * max_frac)
    libres = max_dia - len(hoy_reg)
    elegidos, descartes = [], []
    for c in candidatos:
        motivo_bloqueo = bloqueo(temas[c["tema"]]) if temas else None
        if motivo_bloqueo:
            descartes.append({"tema": c["tema"], "motivo": motivo_bloqueo})
        elif c["tema"] in ocupados:
            descartes.append({"tema": c["tema"], "motivo": "ya producido o en curso"})
        elif libres <= 0:
            descartes.append({"tema": c["tema"], "motivo": f"cupo diario agotado ({max_dia}/día)"})
        elif por_cat.get(c["categoria"], 0) >= max_cat:
            descartes.append({"tema": c["tema"], "motivo": f"límite de categoría «{c['categoria']}» ({max_cat}/día = {int(max_frac*100)} %)"})
        else:
            elegidos.append(c)
            por_cat[c["categoria"]] = por_cat.get(c["categoria"], 0) + 1
            libres -= 1
    return elegidos, descartes


def main():
    esp, a = arrancar("e2")
    d = esp.dir_lote(a.lote)
    radar = leer_json(d / "radar.json")
    if radar is None:
        esp.log("e2", "error", "Falta radar.json en el lote")
        esp.estacion("e2", "error")
        return 1
    temas = catalogo()
    elegidos, descartes = seleccionar(radar["temas"], esp.registro(), esp.config["max_paginas_dia"],
                                      esp.config["max_fraccion_categoria"], hoy(), temas)
    piezas = []
    for n, c in enumerate(elegidos, 1):
        t = temas[c["tema"]]
        p = {"id": f"{d.name}-{n:02d}", "tema": t["id"], "categoria": t["categoria"], "slug": t["slug"],
             "titulo": t.get("titulo_provisional") or t["nombre_zona"], "estacion": "e2", "estado": "en_proceso",
             "motivo": None, "lote": d.name, "fecha": hoy(), "puntuacion_demanda": c["puntuacion"]}
        piezas.append(p)
        esp.anotar_registro(p)
    escribir_json(d / "seleccion.json", {"elegidos": [p["tema"] for p in piezas], "descartados": descartes})
    esp.guardar_piezas(piezas, d.name)
    for x in descartes:
        esp.log("e2", "info", f"No se elige {x['tema']}: {x['motivo']}")
    esp.log("e2", "info", f"Seleccionadas {len(piezas)} piezas: " + ", ".join(p["slug"] for p in piezas))
    esp.estacion("e2", "ok", len(piezas))
    return 0


if __name__ == "__main__":
    sys.exit(main())
