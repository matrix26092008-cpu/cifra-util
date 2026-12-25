"""Repartos directa e inversamente proporcionales de una cantidad entre 2 a 6 partes.

Directo: parte_i = total·v_i / Σv. Inverso: parte_i = total·(1/v_i) / Σ(1/v). La constante es total/Σv (directo) o
total/Σ(1/v) (inverso), de modo que parte_i = k·v_i o parte_i = k/v_i. Fuentes en fabrica/formulas_calculadoras.json.
"""
import math


def _num(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not (math.isfinite(v) and 1e-6 <= v <= 1e9):
        raise ValueError(campo)
    return v


def detalle(total, valores, modo="directo"):
    if modo not in ("directo", "inverso"):
        raise ValueError("modo")
    t = _num(total, "total")
    if not isinstance(valores, (list, tuple)) or not 2 <= len(valores) <= 6:
        raise ValueError("valores")
    v = [_num(x, "valores") for x in valores]
    pesos = v if modo == "directo" else [1 / x for x in v]
    suma = sum(pesos)
    d = {"suma": suma, "constante": t / suma}
    for i, p in enumerate(pesos, 1):
        d["parte%d" % i] = t * p / suma
    return d


def calcular(total, valores, modo="directo"):
    """Lo que le corresponde a la primera parte."""
    return detalle(total, valores, modo)["parte1"]
