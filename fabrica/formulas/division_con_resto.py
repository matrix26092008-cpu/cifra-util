"""División entera (euclídea) de números naturales: dividendo = divisor · cociente + resto, con 0 ≤ resto < divisor.

Además: resultado decimal redondeado a 6 cifras decimales (la mitad, hacia arriba; aritmética entera).
Dividendo de 0 a 1 000 000 000 y divisor de 1 a 1 000 000 000.
La misma lógica está en fabrica/calculadoras/division_con_resto/puro.js.
"""
import math

_LIMITE = 10 ** 9


def _entero(x, campo, minimo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or v != int(v) or not (minimo <= v <= _LIMITE):
        raise ValueError(campo)
    return int(v)


def detalle(dividendo=None, divisor=None):
    a, b = _entero(dividendo, "dividendo", 0), _entero(divisor, "divisor", 1)
    q, r = divmod(a, b)
    millonesimas = (a * 2000000 + b) // (2 * b)
    return {"cociente": q, "resto": r, "comprobacion": b * q + r, "decimal": millonesimas / 1000000,
            "decimal_exacto": (a * 1000000) % b == 0, "exacta": r == 0}


def calcular(dividendo=None, divisor=None):
    """Cociente entero."""
    return detalle(dividendo, divisor)["cociente"]
