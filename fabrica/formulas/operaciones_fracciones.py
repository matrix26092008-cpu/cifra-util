"""Simplificar fracciones y operar con ellas (sumar, restar, multiplicar, dividir).

Fuente: currículo oficial de Matemáticas de cada país (p. ej. Real Decreto 217/2022, ESO, BOE-A-2022-4975, «Operaciones con
números enteros, fraccionarios o decimales»). Aritmética elemental con enteros:
  a/b + c/d = (a·d + c·b)/(b·d)      a/b − c/d = (a·d − c·b)/(b·d)
  a/b × c/d = (a·c)/(b·d)             a/b ÷ c/d = (a·d)/(b·c)    (c ≠ 0)
  simplificar: dividir numerador y denominador entre su máximo común divisor (MCD, algoritmo de Euclides).
El signo siempre queda en el numerador (denominador > 0). Operaciones: «simplificar», «sumar», «restar», «multiplicar»,
«dividir». La misma lógica está en fabrica/calculadoras/operaciones_fracciones/puro.js.
"""
import math

_LIMITE = 10 ** 6
_OPS = ("simplificar", "sumar", "restar", "multiplicar", "dividir")


def _entero(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or v != int(v) or abs(v) > _LIMITE:
        raise ValueError(campo)
    return int(v)


def detalle(operacion, n1=None, d1=None, n2=None, d2=None):
    if operacion not in _OPS:
        raise ValueError("operacion")
    n1, d1 = _entero(n1, "n1"), _entero(d1, "d1")
    if d1 == 0:
        raise ValueError("d1")
    if operacion == "simplificar":
        num, den = n1, d1
    else:
        n2, d2 = _entero(n2, "n2"), _entero(d2, "d2")
        if d2 == 0:
            raise ValueError("d2")
        if operacion == "sumar":
            num, den = n1 * d2 + n2 * d1, d1 * d2
        elif operacion == "restar":
            num, den = n1 * d2 - n2 * d1, d1 * d2
        elif operacion == "multiplicar":
            num, den = n1 * n2, d1 * d2
        else:
            if n2 == 0:
                raise ValueError("n2_div")
            num, den = n1 * d2, d1 * n2
    if den < 0:
        num, den = -num, -den
    m = math.gcd(abs(num), den)
    sn, sd = num // m, den // m
    entero = abs(sn) // sd * (1 if sn >= 0 else -1)
    return {"numerador": sn, "denominador": sd, "mcd": m, "sin_simplificar_num": num, "sin_simplificar_den": den,
            "decimal": sn / sd, "entero": entero, "resto": abs(sn) % sd, "es_entero": sd == 1}


def calcular(operacion, n1=None, d1=None, n2=None, d2=None):
    """Valor decimal del resultado."""
    return detalle(operacion, n1, d1, n2, d2)["decimal"]
