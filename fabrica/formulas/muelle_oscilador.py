"""Oscilador masa-muelle ideal: T = 2π·√(m/k), y despejes de m o k.

modo: T (periodo a partir de m y k), m (masa a partir de T y k) o k (constante a partir de m y T).
La misma lógica está en fabrica/calculadoras/muelle_oscilador/puro.js.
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


def detalle(modo=None, m=None, k=None, T=None):
    if modo not in ("T", "m", "k"):
        raise ValueError("modo")
    if modo == "T":
        m, k = _num(m, "m"), _num(k, "k")
        T = 2 * math.pi * math.sqrt(m / k)
        res = T
    elif modo == "m":
        T, k = _num(T, "T"), _num(k, "k")
        m = k * (T / (2 * math.pi)) ** 2
        res = m
    else:
        m, T = _num(m, "m"), _num(T, "T")
        k = m * (2 * math.pi / T) ** 2
        res = k
    return {"resultado": res, "m": m, "k": k, "T": T, "f": 1 / T, "w": 2 * math.pi / T}


def calcular(modo=None, m=None, k=None, T=None):
    """T (modo T), m (modo m) o k (modo k)."""
    return detalle(modo, m, k, T)["resultado"]
