"""Rendimiento de una máquina térmica y rendimiento máximo (Carnot).

modo: calor (q1 = calor absorbido del foco caliente, w = trabajo; η = w/q1·100, calor cedido q2 = q1 − w)
o carnot (t1 = foco caliente, t2 = foco frío, en K; η máx = (1 − t2/t1)·100).
La misma lógica está en fabrica/calculadoras/maquina_termica_rendimiento/puro.js.
"""
import math


def _num(x, campo, maximo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or abs(v) > maximo:
        raise ValueError(campo)
    return v


def detalle(modo=None, q1=None, w=None, t1=None, t2=None):
    if modo not in ("calor", "carnot"):
        raise ValueError("modo")
    cedido = None
    if modo == "calor":
        q1 = _num(q1, "q1", 1e15)
        if q1 <= 0:
            raise ValueError("q1")
        w = _num(w, "w", 1e15)
        if w < 0 or w > q1:
            raise ValueError("w")
        rend = w / q1 * 100
        cedido = q1 - w
    else:
        t1 = _num(t1, "t1", 1e9)
        if t1 <= 0:
            raise ValueError("t1")
        t2 = _num(t2, "t2", 1e9)
        if t2 <= 0 or t2 > t1:
            raise ValueError("t2")
        rend = (1 - t2 / t1) * 100
    return {"resultado": rend, "cedido": cedido, "perdido_pct": 100 - rend}


def calcular(modo=None, q1=None, w=None, t1=None, t2=None):
    """Rendimiento en %."""
    return detalle(modo, q1, w, t1, t2)["resultado"]
