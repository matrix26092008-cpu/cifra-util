"""Energía cinética y energía potencial gravitatoria cerca de la superficie de la Tierra.

  Ec = ½ · m · v²      Ep = m · g · h      suma = Ec + Ep   (julios)
m en kg (mayor que 0), v en m/s (0 o más), h en m sobre el nivel de referencia (0 o más),
g en m/s² (mayor que 0; el valor normal es 9,80665).
La misma lógica está en fabrica/calculadoras/energia_cinetica_potencial/puro.js.
"""
import math


def _num(x, campo, maximo, cero=True):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or v < 0 or v > maximo or (v == 0 and not cero):
        raise ValueError(campo)
    return v


def detalle(m=None, v=None, h=None, g=None):
    m = _num(m, "m", 1e9, False)
    v = _num(v, "v", 1e6)
    h = _num(h, "h", 1e6)
    g = _num(g, "g", 1000, False)
    ec = 0.5 * m * v * v
    ep = m * g * h
    return {"resultado": ec, "cinetica": ec, "potencial": ep, "suma": ec + ep}


def calcular(m=None, v=None, h=None, g=None):
    """Energía cinética en julios."""
    return detalle(m, v, h, g)["resultado"]
