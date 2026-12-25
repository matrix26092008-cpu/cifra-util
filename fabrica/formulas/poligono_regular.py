"""Polígono regular de n lados de longitud l: ángulos, perímetro, apotema, radio y área.

Geometría elemental: suma de ángulos interiores (n − 2)·180°, ángulo interior (n − 2)·180°/n, ángulos exterior y
central 360°/n, perímetro n·l, apotema l/(2·tan(π/n)), radio circunscrito l/(2·sen(π/n)) y área perímetro·apotema/2.
Fuentes por país en fabrica/formulas_calculadoras.json.
"""
import math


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


def detalle(n, lado):
    nv = _num(n, "n", 3, 1000)
    if nv != int(nv):
        raise ValueError("n")
    nv = int(nv)
    l = _num(lado, "lado", 1e-6, 1e9)
    apotema = l / (2 * math.tan(math.pi / nv))
    perimetro = nv * l
    return {"interior": (nv - 2) * 180 / nv, "exterior": 360 / nv, "central": 360 / nv,
            "suma": (nv - 2) * 180, "perimetro": perimetro, "apotema": apotema,
            "radio": l / (2 * math.sin(math.pi / nv)), "area": perimetro * apotema / 2}


def calcular(n, lado):
    """Ángulo interior en grados."""
    return detalle(n, lado)["interior"]
