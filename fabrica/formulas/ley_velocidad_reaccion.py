"""Ley de velocidad v = k·[A]^m·[B]^n.

modo: v (velocidad a partir de k), k (constante a partir de una velocidad medida) u orden
(orden respecto de A con dos experimentos en los que solo cambia [A]: m = ln(v2/v1)/ln(a2/a1)).
Concentraciones en mol/L, velocidades en mol/(L·s). m y n son enteros de 0 a 3.
La misma lógica está en fabrica/calculadoras/ley_velocidad_reaccion/puro.js.
"""
import math

MODOS = ("v", "k", "orden")


def _num(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or not 1e-12 <= v <= 1e12:
        raise ValueError(campo)
    return v


def _orden(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if v not in (0, 1, 2, 3):
        raise ValueError(campo)
    return int(v)


def detalle(modo=None, k=None, vel=None, a=None, b=None, m=1, n=0, a1=None, v1=None, a2=None, v2=None):
    if modo not in MODOS:
        raise ValueError("modo")
    if modo == "orden":
        x1, y1, x2, y2 = _num(a1, "a1"), _num(v1, "v1"), _num(a2, "a2"), _num(v2, "v2")
        if abs(x2 / x1 - 1) < 1e-9:
            raise ValueError("a2")
        orden = math.log(y2 / y1) / math.log(x2 / x1)
        return {"orden": orden, "rc": x2 / x1, "rv": y2 / y1, "resultado": orden}
    m, n = _orden(m, "m"), _orden(n, "n")
    a = _num(a, "a")
    b = _num(b, "b") if n else 1.0
    producto = a ** m * b ** n
    if modo == "v":
        k = _num(k, "k")
        vel = k * producto
    else:
        vel = _num(vel, "vel")
        k = vel / producto
    return {"vel": vel, "k": k, "total": m + n, "resultado": vel if modo == "v" else k}


def calcular(modo=None, k=None, vel=None, a=None, b=None, m=1, n=0, a1=None, v1=None, a2=None, v2=None):
    """Velocidad, constante de velocidad u orden respecto de A, según «modo»."""
    return detalle(modo, k, vel, a, b, m, n, a1, v1, a2, v2)["resultado"]
