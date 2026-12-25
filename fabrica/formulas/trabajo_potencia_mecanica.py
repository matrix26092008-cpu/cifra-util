"""Trabajo de una fuerza constante en un desplazamiento recto y potencia media.

  W = F · d · cos(θ)      P = W / t
F en N (> 0), d en m (> 0), t en s (> 0), todos hasta 1e9. ang (θ, opcional) es el ángulo entre fuerza y
desplazamiento, de 0 a 180 grados; sin él vale 0. La misma lógica está en fabrica/calculadoras/trabajo_potencia_mecanica/puro.js.
"""
import math


def _num(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v):
        raise ValueError(campo)
    return v


def _pos(x, campo):
    v = _num(x, campo)
    if not 0 < v <= 1e9:
        raise ValueError(campo)
    return v


def detalle(f=None, d=None, t=None, ang=None):
    f, d, t = _pos(f, "f"), _pos(d, "d"), _pos(t, "t")
    a = 0.0 if ang is None or ang == "" else _num(ang, "ang")
    if not 0 <= a <= 180:
        raise ValueError("ang")
    c = 0.0 if a == 90 else math.cos(math.radians(a))
    trabajo = f * d * c
    return {"w": trabajo, "p": trabajo / t, "fu": f * c, "f": f, "d": d, "t": t, "ang": a}


def calcular(f=None, d=None, t=None, ang=None):
    """El trabajo en julios."""
    return detalle(f, d, t, ang)["w"]
