"""Máximo común divisor (MCD) y mínimo común múltiplo (mcm) de dos números naturales.

Fuente: currículo oficial de Matemáticas de cada país (divisores, múltiplos, factores comunes y múltiplos comunes).
  MCD(a, b): algoritmo de Euclides (MCD(a, 0) = a; MCD(a, b) = MCD(b, a mod b)).
  mcm(a, b) = a · b / MCD(a, b)      (propiedad: MCD · mcm = a · b)
Enteros entre 1 y 1 000 000. La misma lógica está en fabrica/calculadoras/mcd_mcm/puro.js.
"""
import math

_LIMITE = 10 ** 6


def _entero(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or v != int(v) or not (1 <= v <= _LIMITE):
        raise ValueError(campo)
    return int(v)


def detalle(a=None, b=None):
    a, b = _entero(a, "a"), _entero(b, "b")
    m = math.gcd(a, b)
    return {"mcd": m, "mcm": a // m * b, "a_entre_mcd": a // m, "b_entre_mcd": b // m, "coprimos": m == 1}


def calcular(a=None, b=None):
    """Máximo común divisor."""
    return detalle(a, b)["mcd"]
