"""Longitud de arco y área de un sector circular, con el ángulo en grados o en radianes.

Geometría elemental: con θ en radianes, arco s = r·θ, área A = r²·θ/2 y perímetro del sector P = s + 2r.
En grados, θ = α·π/180. Fuentes por país en fabrica/formulas_calculadoras.json.
"""
import math

_MIN, _MAX = 1e-6, 1e9
_VUELTA = {"grados": 360.0, "rad": 2 * math.pi}


def _num(x, campo, minimo, maximo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not (math.isfinite(v) and minimo <= v <= maximo):
        raise ValueError(campo)
    return v


def detalle(radio, angulo, unidad="grados"):
    if unidad not in _VUELTA:
        raise ValueError("unidad")
    r = _num(radio, "radio", _MIN, _MAX)
    a = _num(angulo, "angulo", _MIN, _VUELTA[unidad] + 1e-9)
    rad = a * math.pi / 180 if unidad == "grados" else a
    arco = r * rad
    return {"arco": arco, "area": r * r * rad / 2, "perimetro": arco + 2 * r, "rad": rad,
            "grados": rad * 180 / math.pi, "fraccion": rad / (2 * math.pi)}


def calcular(radio, angulo, unidad="grados"):
    """Longitud del arco, en la misma unidad que el radio."""
    return detalle(radio, angulo, unidad)["arco"]
