"""Volumen y superficie de cuerpos geométricos: cubo, prisma rectangular, cilindro, esfera y cono.

Fuente: Real Decreto 217/2022 (enseñanzas mínimas de la ESO, BOE-A-2022-4975), Matemáticas, sentido de la medida:
«Perímetros, áreas y volúmenes: interpretación, obtención de fórmulas y aplicación en formas planas y tridimensionales»
(y «Longitudes, áreas y volúmenes en figuras planas y tridimensionales»). El BOE fija el contenido, no escribe las
fórmulas: son las de la geometría elemental (π = Math.PI).
  Cubo (arista a):                 V = a³,          S = 6a²
  Prisma rectangular (a, b, c):    V = a·b·c,       S = 2(ab + bc + ac)
  Cilindro (radio a, altura b):    V = π·a²·b,      S = 2π·a·(a + b)
  Esfera (radio a):                V = (4/3)·π·a³, S = 4π·a²
  Cono (radio a, altura b):        V = (1/3)·π·a²·b, S = π·a·(a + g) con g = √(a² + b²)
"""
import math

FIGURAS = ("cubo", "prisma", "cilindro", "esfera", "cono")
_LIMITE = 1e6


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
    if figura == "cubo":
        return {"volumen": a ** 3, "superficie": 6 * a * a}
    if figura == "esfera":
        return {"volumen": 4 / 3 * math.pi * a ** 3, "superficie": 4 * math.pi * a * a}
    b = _num(b, "b")
    if figura == "cilindro":
        return {"volumen": math.pi * a * a * b, "superficie": 2 * math.pi * a * (a + b)}
    if figura == "cono":
        g = math.sqrt(a * a + b * b)
        return {"volumen": math.pi * a * a * b / 3, "superficie": math.pi * a * (a + g), "generatriz": g}
    c = _num(c, "c")
    return {"volumen": a * b * c, "superficie": 2 * (a * b + b * c + a * c)}


def calcular(figura, a=None, b=None, c=None):
    """Volumen del cuerpo, en unidades cúbicas de la longitud introducida."""
    return detalle(figura, a, b, c)["volumen"]
