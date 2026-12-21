"""Conversión de peso corporal entre kilogramos, libras y stones (con stones + libras).

Fuentes:
  BOE, Real Decreto 2032/2009 (BOE-A-2010-927), tabla 1: el kilogramo (kg) es la unidad SI de masa.
  NIST SP 811, apéndice B.8: 1 lb (avoirdupois) = 0,45359237 kg (exacto).
  Legislation.gov.uk, Weights and Measures Act 1985, anexo 1 (parte VI): «Stone = 14 pounds»; «Pound = 0.453 592 37 kilogram».
Todo pasa por el kilogramo con factores exactos (fracciones). Si la unidad de origen es el stone, «libras» son las libras
que se suman a los stones enteros (11 st 4 lb: valor = 11, libras = 4); con otra unidad de origen «libras» se ignora.
Salidas extra: st_enteras (stones completos) y st_libras (libras que sobran), para escribir «11 st 4 lb».
"""
import math
from fractions import Fraction as F

_LB = F("0.45359237")
# kilogramos que vale una unidad
FACTOR = {"kg": F(1), "lb": _LB, "st": 14 * _LB}
ORDEN = ("kg", "lb", "st")
LIMITE = 1e6


def _numero(x, tope=LIMITE):
    return not isinstance(x, bool) and isinstance(x, (int, float)) and x == x and 0 <= x <= tope


def detalle(valor, de, a, libras=0):
    if not isinstance(de, str) or de not in FACTOR:
        raise ValueError("de")
    if not isinstance(a, str) or a not in FACTOR:
        raise ValueError("a")
    if not _numero(valor):
        raise ValueError("valor")
    extra = F(0)
    if de == "st":
        if not _numero(libras):
            raise ValueError("libras")
        extra = F(libras) * FACTOR["lb"]
    base = F(valor) * FACTOR[de] + extra
    todas = {u: float(base / FACTOR[u]) for u in ORDEN}
    enteras = math.floor(todas["st"] + 1e-9)
    todas["st_enteras"] = enteras
    todas["st_libras"] = max(0.0, todas["lb"] - 14 * enteras)
    todas["resultado"] = todas[a]
    return todas


def calcular(valor, de, a, libras=0):
    """Peso convertido de la unidad «de» a la unidad «a»."""
    return detalle(valor, de, a, libras)["resultado"]
