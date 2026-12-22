"""Logaritmo de x en base b (b = 10, e, 2 u otra).

  log_b(x) = ln(x) / ln(b)     (es el exponente y que cumple b^y = x)
Requiere x > 0, b > 0 y b != 1. La misma lógica está en fabrica/calculadoras/logaritmo/puro.js.
"""
import math

_MAX = 1e15
_BASES = {"10": 10.0, "e": math.e, "2": 2.0}


def _num(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or v <= 0 or v > _MAX:
        raise ValueError(campo)
    return v


def _limpio(y):
    r = math.floor(y + 0.5)
    return float(r) if abs(y - r) < 1e-12 else y


def detalle(x=None, base="10", b=None):
    base = str(base)
    if base not in ("10", "e", "2", "otra"):
        raise ValueError("base")
    x = _num(x, "x")
    if base == "otra":
        b = _num(b, "b")
        if abs(b - 1) < 1e-6:
            raise ValueError("b")
    else:
        b = _BASES[base]
    if b == 10:
        y = math.log10(x)
    elif b == 2:
        y = math.log2(x)
    else:
        y = math.log(x) / math.log(b)
    y = _limpio(y)
    return {"resultado": y, "base_usada": b, "ln": _limpio(math.log(x)),
            "log10": _limpio(math.log10(x)), "log2": _limpio(math.log2(x))}


def calcular(x=None, base="10", b=None):
    """Logaritmo de x en la base elegida."""
    return detalle(x, base, b)["resultado"]
