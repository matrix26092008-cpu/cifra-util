"""Péndulo simple (pequeñas oscilaciones): T = 2π·√(L/g), y despejes de L o g.

modo: T (periodo a partir de L y g), L (longitud a partir de T y g) o g (gravedad a partir de L y T).
La misma lógica está en fabrica/calculadoras/periodo_pendulo/puro.js.
"""
import math


def _num(x, campo, minimo=1e-6, maximo=1e9):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or v < minimo or v > maximo:
        raise ValueError(campo)
    return v


def detalle(modo=None, L=None, T=None, g=None):
    if modo not in ("T", "L", "g"):
        raise ValueError("modo")
    if modo == "T":
        L, g = _num(L, "L"), _num(g, "g")
        T = 2 * math.pi * math.sqrt(L / g)
        res = T
    elif modo == "L":
        T, g = _num(T, "T"), _num(g, "g")
        L = g * (T / (2 * math.pi)) ** 2
        res = L
    else:
        L, T = _num(L, "L"), _num(T, "T")
        g = L * (2 * math.pi / T) ** 2
        res = g
    return {"resultado": res, "L": L, "T": T, "g": g, "f": 1 / T}


def calcular(modo=None, L=None, T=None, g=None):
    """T (modo T), L (modo L) o g (modo g)."""
    return detalle(modo, L, T, g)["resultado"]
