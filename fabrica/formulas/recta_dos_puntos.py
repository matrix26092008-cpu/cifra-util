"""Recta que pasa por dos puntos (x1, y1) y (x2, y2).

  pendiente              m = (y2 − y1) / (x2 − x1)
  ordenada en el origen  n = (y1·x2 − y2·x1) / (x2 − x1)
  corte con el eje X     x = −n/m   (solo si m ≠ 0)
Si x1 = x2 la recta es vertical y no tiene pendiente (error «vertical»).
La misma lógica está en fabrica/calculadoras/recta_dos_puntos/puro.js.
"""
import math

_MAX = 1e6


def _num(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or abs(v) > _MAX:
        raise ValueError(campo)
    return v


def detalle(x1=None, y1=None, x2=None, y2=None):
    x1, y1 = _num(x1, "x1"), _num(y1, "y1")
    x2, y2 = _num(x2, "x2"), _num(y2, "y2")
    if x1 == x2:
        raise ValueError("vertical")
    m = (y2 - y1) / (x2 - x1) + 0.0
    n = (y1 * x2 - y2 * x1) / (x2 - x1) + 0.0
    if not (math.isfinite(m) and math.isfinite(n)) or abs(m) > 1e12 or abs(n) > 1e12:
        raise ValueError("vertical")
    corte = None if m == 0 else -n / m + 0.0
    return {"resultado": m, "pendiente": m, "ordenada": n, "corte_x": corte}


def calcular(x1=None, y1=None, x2=None, y2=None):
    """Pendiente de la recta."""
    return detalle(x1, y1, x2, y2)["resultado"]
