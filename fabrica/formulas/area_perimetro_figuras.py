"""Área y perímetro de figuras planas: cuadrado, rectángulo, triángulo y círculo.

Fuente: Real Decreto 157/2022 (enseñanzas mínimas de Educación Primaria, BOE-A-2022-3296): «Estrategias para el cálculo de
áreas y perímetros de figuras planas»; Real Decreto 217/2022 (ESO, BOE-A-2022-4975): «Perímetros, áreas y volúmenes:
interpretación, obtención de fórmulas y aplicación en formas planas y tridimensionales». El BOE fija el contenido, no escribe
las fórmulas: son las de la geometría elemental.
  Cuadrado (lado a):          A = a²,           P = 4a
  Rectángulo (base a, alt. b): A = a·b,          P = 2(a + b)
  Triángulo (lados a, b, c):  A = √(s(s−a)(s−b)(s−c)) con s = (a+b+c)/2 (Herón),  P = a + b + c
  Círculo (radio a):          A = π·a²,         P = 2π·a   (π = Math.PI)
"""
import math

FIGURAS = ("cuadrado", "rectangulo", "triangulo", "circulo")
_LIMITE = 1e9


def _num(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not (math.isfinite(v) and 0 < v <= _LIMITE):
        raise ValueError(campo)
    return v


def detalle(figura, a=None, b=None, c=None):
    if figura not in FIGURAS:
        raise ValueError("figura")
    a = _num(a, "a")
    if figura == "cuadrado":
        return {"area": a * a, "perimetro": 4 * a}
    if figura == "circulo":
        return {"area": math.pi * a * a, "perimetro": 2 * math.pi * a, "diametro": 2 * a}
    b = _num(b, "b")
    if figura == "rectangulo":
        return {"area": a * b, "perimetro": 2 * (a + b)}
    c = _num(c, "c")
    if not (a + b > c and a + c > b and b + c > a):
        raise ValueError("c")
    s = (a + b + c) / 2
    return {"area": math.sqrt(s * (s - a) * (s - b) * (s - c)), "perimetro": a + b + c}


def calcular(figura, a=None, b=None, c=None):
    """Área de la figura, en unidades cuadradas de la longitud introducida."""
    return detalle(figura, a, b, c)["area"]
