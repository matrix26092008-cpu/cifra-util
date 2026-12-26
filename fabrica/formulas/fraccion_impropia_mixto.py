"""Fracción impropia ↔ número mixto (parte entera más fracción propia).

Fuente: currículo oficial de cada país que nombra estas dos formas (p. ej. Decreto 38/2022 de Castilla y León, BOCyL,
6.º de primaria: «Fracciones propias e impropias. El número mixto»; national curriculum in England, year 5).
Aritmética elemental con enteros:
  impropia → mixto:  n = e · d + r  con 0 ≤ r < d   (división entera de n entre d)  →  e r/d
  mixto → impropia:  e p/d = (e · d + p) / d        con 0 ≤ p < d
La parte fraccionaria se da también reducida dividiendo entre mcd(r, d). La misma lógica está en
fabrica/calculadoras/fraccion_impropia_mixto/puro.js.
"""
import math

_LIM_NUM = 10 ** 9
_LIM_DEN = 10 ** 6
_LIM_ENT = 10 ** 6


def _entero(x, campo, lo, hi):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or v != int(v) or v < lo or v > hi:
        raise ValueError(campo)
    return int(v)


def detalle(modo, numerador=None, denominador=None, entero=None, parte=None):
    """modo «impropia»: numerador y denominador. modo «mixto»: entero, parte (numerador de la fracción) y denominador."""
    if modo == "impropia":
        n = _entero(numerador, "numerador", 0, _LIM_NUM)
        d = _entero(denominador, "denominador", 1, _LIM_DEN)
        e, r = divmod(n, d)
    elif modo == "mixto":
        e = _entero(entero, "entero", 0, _LIM_ENT)
        d = _entero(denominador, "denominador", 1, _LIM_DEN)
        r = _entero(parte, "parte", 0, d - 1)
        n = e * d + r
    else:
        raise ValueError("modo")
    g = math.gcd(r, d) if r else d
    return {"modo": modo, "entero": e, "resto": r, "denominador": d, "numerador_impropio": n, "mcd": g,
            "resto_reducido": r // g, "denominador_reducido": d // g, "decimal": n / d,
            "es_entero": r == 0, "es_impropia": n >= d}


def calcular(modo, numerador=None, denominador=None, entero=None, parte=None):
    """Parte entera del número mixto (modo «impropia») o numerador de la fracción impropia (modo «mixto»)."""
    d = detalle(modo, numerador, denominador, entero, parte)
    return d["entero"] if modo == "impropia" else d["numerador_impropio"]
