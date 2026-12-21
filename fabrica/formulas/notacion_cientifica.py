"""Notación científica: pasar un número a m × 10^k (1 ≤ |m| < 10, k entero) y recuperar el número decimal.

Fuente: currículo oficial de Matemáticas de cada país (p. ej. Real Decreto 217/2022, ESO, BOE-A-2022-4975, «Números grandes
y pequeños: notación exponencial y científica y uso de la calculadora»). Definición:
  x = m × 10^k con 1 ≤ |m| < 10 y k entero; k = ⌊log10 |x|⌋ y m = x / 10^k.
Las cifras de m son las cifras significativas del número escrito (representación decimal más corta que lo identifica).
Modos: «a_cientifica» (campo `valor`, un número decimal distinto de 0) y «a_decimal» (campos `mantisa` y `exponente`:
se obtiene mantisa × 10^exponente y se normaliza). La misma lógica está en fabrica/calculadoras/notacion_cientifica/puro.js.
"""
import math
from decimal import Decimal

_MODOS = ("a_cientifica", "a_decimal")


def _num(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v):
        raise ValueError(campo)
    return v


def _repr_corta(x):
    """Texto de un float igual que Number.prototype.toString de JavaScript no hace falta: solo dígitos y exponente."""
    d = Decimal(repr(float(x)))
    sg, dig, ex = d.as_tuple()
    dig = list(dig)
    while len(dig) > 1 and dig[-1] == 0:
        dig.pop()
        ex += 1
    return "".join(map(str, dig)), ex + len(dig) - 1


def detalle(modo, valor=None, mantisa=None, exponente=None):
    if modo not in _MODOS:
        raise ValueError("modo")
    if modo == "a_cientifica":
        v = _num(valor, "valor")
        if v == 0:
            raise ValueError("cero")
        if abs(v) > 1e50 or abs(v) < 1e-50:
            raise ValueError("valor")
    else:
        m = _num(mantisa, "mantisa")
        if m == 0:
            raise ValueError("cero")
        if abs(m) < 1e-4 or abs(m) > 1e9:
            raise ValueError("mantisa")
        k = _num(exponente, "exponente")
        if k != int(k) or abs(k) > 50:
            raise ValueError("exponente")
        v = float(f"{repr(float(m))}e{int(k)}")
        if not math.isfinite(v) or abs(v) > 1e50 or abs(v) < 1e-50:
            raise ValueError("desborde")
    dig, k = _repr_corta(v)
    mant = float(dig[0] + ("." + dig[1:] if len(dig) > 1 else "")) * (-1 if v < 0 else 1)
    return {"valor": v, "mantisa": mant, "exponente": k, "cifras": len(dig), "digitos": dig}


def calcular(modo, valor=None, mantisa=None, exponente=None):
    """Exponente k de la notación científica m × 10^k."""
    return detalle(modo, valor, mantisa, exponente)["exponente"]
