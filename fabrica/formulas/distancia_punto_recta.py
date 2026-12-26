"""Distancia de un punto a una recta del plano y pie de la perpendicular.

Recta a·x + b·y + c = 0 (a y b no nulos a la vez), punto (x0, y0). Con v = a·x0 + b·y0 + c y n = √(a² + b²):
  distancia = |v|/n;  pie H = (x0 − a·v/n², y0 − b·v/n²).
Cada dato es 0 o de valor absoluto entre 1e-6 y 1e6.
La misma lógica está en fabrica/calculadoras/distancia_punto_recta/puro.js.
"""
import math


def _num(v, campo):
    if v is None or v == "" or isinstance(v, bool):
        raise ValueError(campo)
    try:
        x = float(v)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(x) or (x != 0 and not 1e-6 <= abs(x) <= 1e6):
        raise ValueError(campo)
    return x + 0.0


def detalle(a=None, b=None, c=None, x0=None, y0=None):
    a, b, c = _num(a, "a"), _num(b, "b"), _num(c, "c")
    x0, y0 = _num(x0, "x0"), _num(y0, "y0")
    if a == 0 and b == 0:
        raise ValueError("recta")
    v = a * x0 + b * y0 + c
    # el punto está en la recta salvo el error de redondeo
    if abs(v) <= 1e-12 * (abs(a * x0) + abs(b * y0) + abs(c)):
        v = 0.0
    n2 = a * a + b * b
    n = math.sqrt(n2)
    t = v / n2
    return {"distancia": abs(v) / n, "pie_x": x0 - a * t + 0.0, "pie_y": y0 - b * t + 0.0,
            "valor": v, "norma": n}


def calcular(a=None, b=None, c=None, x0=None, y0=None):
    """Distancia del punto a la recta."""
    return detalle(a, b, c, x0, y0)["distancia"]
