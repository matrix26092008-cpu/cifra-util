"""Ecuaciones e inecuaciones con valor absoluto: |a·x + b|  (=, <, ≤, >, ≥)  c, con a ≠ 0.

Fuente: currículo oficial de Matemáticas de cada país (p. ej. Comunidad de Madrid, Decreto 64/2022, Matemáticas I,
«Inecuaciones polinómicas, racionales y de valor absoluto sencillas»). Método estándar: |u| es la distancia de u a 0.
  centro = −b/a, radio = c/|a|. Con c > 0 los puntos frontera son centro ∓ radio: = son esos dos puntos,
  < y ≤ el segmento entre ellos, > y ≥ las dos semirrectas de fuera.
  c = 0: |u| = 0 solo en el centro. c < 0: |u| nunca es menor ni igual y siempre es mayor.
signo: "eq", "lt", "le", "gt", "ge". Cada número es 0 o de valor absoluto entre 1e-6 y 1e6.
Salida: «intervalos» = lista de [inicio, fin, incluye_inicio, incluye_fin]; None = infinito. Un punto es [p, p, True, True].
La misma lógica está en fabrica/calculadoras/ecuacion_valor_absoluto/puro.js.
"""
import math

SIGNOS = ("eq", "lt", "le", "gt", "ge")


def _num(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or (v != 0 and not 1e-6 <= abs(v) <= 1e6):
        raise ValueError(campo)
    return v


def detalle(a=None, b=None, c=None, signo="eq"):
    a, b, c = _num(a, "a"), _num(b, "b"), _num(c, "c")
    if a == 0:
        raise ValueError("a0")
    if signo not in SIGNOS:
        raise ValueError("signo")
    centro = -b / a + 0.0
    radio = c / abs(a) + 0.0
    todo = [[None, None, False, False]]
    x1 = x2 = None
    if c > 0:
        x1, x2 = sorted([(-c - b) / a + 0.0, (c - b) / a + 0.0])
        if signo == "eq":
            iv, forma = [[x1, x1, True, True], [x2, x2, True, True]], "dos_puntos"
        elif signo in ("lt", "le"):
            iv, forma = [[x1, x2, signo == "le", signo == "le"]], "segmento"
        else:
            iv, forma = [[None, x1, False, signo == "ge"], [x2, None, signo == "ge", False]], "dos_semirrectas"
    elif c == 0:
        x1 = x2 = centro
        if signo in ("eq", "le"):
            iv, forma = [[centro, centro, True, True]], "punto"
        elif signo == "lt":
            iv, forma = [], "vacio"
        elif signo == "gt":
            iv, forma = [[None, centro, False, False], [centro, None, False, False]], "menos_punto"
        else:
            iv, forma = todo, "reales"
    else:
        iv, forma = (todo, "reales") if signo in ("gt", "ge") else ([], "vacio")
    return {"centro": centro, "radio": radio if c >= 0 else None, "x1": x1, "x2": x2, "forma": forma,
            "n_intervalos": len(iv), "intervalos": iv}


def calcular(a=None, b=None, c=None, signo="eq"):
    """Número de puntos o intervalos que forman la solución: 0, 1 o 2."""
    return detalle(a, b, c, signo)["n_intervalos"]
