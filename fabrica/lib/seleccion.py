"""Lógica de selección compartida por la estación 2 y por el estado del panel (qué haría el selector a continuación)."""
from __future__ import annotations

import math

from fabrica_comun import FABRICA, RAIZ, leer_json

ESTADOS_QUE_CUENTAN = ("en_proceso", "esperando_redaccion", "aprobada", "empaquetada")


def bloqueo(tema):
    """Motivo por el que un tema no se puede producir hoy (no gasta cupo), o None."""
    if tema["categoria"] == "vivienda":
        return None
    if tema["categoria"] == "calculadoras":
        # La fórmula debe estar registrada con fuente, URL y casos de prueba (el control de calidad lo comprueba entero)
        from calculadoras import formula, validar_registro
        fallos = validar_registro(formula(tema.get("formula")), tema.get("formula") or "?")
        return ("bloqueado: " + fallos[0]) if fallos else None
    reg = leer_json(FABRICA / "formulas_verificadas.json", {"formulas": []})["formulas"]
    if not any(f.get("id") == tema.get("requiere_formula") for f in reg):
        return f"bloqueado: la fórmula «{tema.get('requiere_formula')}» no está verificada contra BOE/AEAT"
    faltan = [x for x in tema.get("requiere_datos", []) if not (RAIZ / "data" / x).exists()]
    if faltan:
        return "bloqueado: faltan datos oficiales (" + ", ".join(faltan) + ")"
    return None


def seleccionar(candidatos, registro, max_dia, max_frac, fecha, temas=None):
    """Respeta el orden recibido (los temas devueltos por el usuario van primero), el tope diario y el 40 % por categoría."""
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
