"""Conversión de temperatura entre grados Celsius, Fahrenheit, Rankine y kelvin.

Fuentes: NIST SP 811, apéndice B.8: T/K = t/°C + 273.15; T/K = (t/°F + 459.67)/1.8; T/K = (T/°R)/1.8.
BIPM, SI Brochure, 9.ª ed.: t/°C = T/K − 273.15.
La misma lógica está en fabrica/calculadoras/temperatura_conversion/puro.js.
"""
from fractions import Fraction as F

ORDEN = ("C", "F", "K", "R")
LIMITE = 1e12


def detalle(valor, de, a):
    if de not in ORDEN:
        raise ValueError("de")
    if a not in ORDEN:
        raise ValueError("a")
    if isinstance(valor, bool) or not isinstance(valor, (int, float)) or not -LIMITE <= valor <= LIMITE:
        raise ValueError("valor")
    v = F(str(valor))
    k = {"K": v, "C": v + F("273.15"), "F": (v + F("459.67")) / F("1.8"), "R": v / F("1.8")}[de]
    if k < 0:
        raise ValueError("valor")
    salida = {"C": k - F("273.15"), "F": k * F("1.8") - F("459.67"), "K": k, "R": k * F("1.8")}
    todas = {u: float(salida[u]) for u in ORDEN}
    return {**todas, "resultado": todas[a], "todas": todas}


def calcular(valor, de, a):
    """Temperatura convertida de la unidad «de» a la unidad «a»."""
    return detalle(valor, de, a)["resultado"]
