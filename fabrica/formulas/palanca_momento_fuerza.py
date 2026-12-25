"""Momento de una fuerza (M = F · d) y equilibrio de la palanca (F1 · d1 = F2 · d2).

modo indica qué se calcula: m (momento de F1, N·m), f2 (fuerza que equilibra, N) o d2 (brazo que equilibra, m).
d1 y d2 son distancias perpendiculares desde el eje de giro hasta la recta de acción de cada fuerza.
La misma lógica está en fabrica/calculadoras/palanca_momento_fuerza/puro.js.
"""
import math


def _num(x, campo, maximo, positivo=False):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or v < 0 or v > maximo or (positivo and v == 0):
        raise ValueError(campo)
    return v


def detalle(modo=None, f1=None, d1=None, f2=None, d2=None):
    if modo not in ("m", "f2", "d2"):
        raise ValueError("modo")
    fa, da = _num(f1, "f1", 1e9), _num(d1, "d1", 1e6)
    momento = fa * da
    fb = db = None
    if modo == "f2":
        db = _num(d2, "d2", 1e6, True)
        fb = momento / db
    elif modo == "d2":
        fb = _num(f2, "f2", 1e9, True)
        db = momento / fb
    res = {"m": momento, "f2": fb, "d2": db}[modo]
    return {"resultado": res, "momento": momento, "f1": fa, "d1": da, "f2": fb, "d2": db}


def calcular(modo=None, f1=None, d1=None, f2=None, d2=None):
    """La magnitud que pide modo."""
    return detalle(modo, f1, d1, f2, d2)["resultado"]
