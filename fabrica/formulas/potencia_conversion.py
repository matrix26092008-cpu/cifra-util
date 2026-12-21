"""Conversión de potencia entre vatios, kilovatios, caballo de vapor métrico (CV), hp mecánico y hp eléctrico.

Fuentes:
  BOE, Real Decreto 2032/2009 (BOE-A-2010-927), tabla 3: vatio (W) = J/s.
  BIPM, The International System of Units (SI), 9.ª edición, tabla 4: «power, radiant flux: watt, W, J/s».
  NIST SP 811, apéndice B.8: «horsepower (550 ft·lbf/s) (hp) → watt: 7.456 999 E+02», «horsepower (electric) → watt: 7.46 E+02»,
  «horsepower (metric) → watt: 7.354 988 E+02», «kilogram-force (kgf) → newton: 9.806 65 E+00 (exacto)».
Definiciones usadas (todas exactas, en vatios): 1 kW = 1000 W; 1 CV = 75 kgf·m/s = 75 · 9,80665 W = 735,49875 W; 1 hp = 550 ft·lbf/s
= 550 · 0,3048 · 0,45359237 · 9,80665 W = 745,69987158227022 W; 1 hp eléctrico = 746 W.
Todas las potencias se pasan por el vatio con factores exactos (fracciones).
"""
from fractions import Fraction as F

_G = F("9.80665")
# vatios que vale una unidad
FACTOR = {
    "W": F(1),
    "kW": F(1000),
    "CV": 75 * _G,
    "hp": 550 * F("0.3048") * F("0.45359237") * _G,
    "hp_e": F(746),
}
ORDEN = ("W", "kW", "CV", "hp", "hp_e")
LIMITE = 1e12


def detalle(valor, de, a):
    if not isinstance(de, str) or de not in FACTOR:
        raise ValueError("de")
    if not isinstance(a, str) or a not in FACTOR:
        raise ValueError("a")
    if isinstance(valor, bool) or not isinstance(valor, (int, float)) or valor != valor or not 0 <= valor <= LIMITE:
        raise ValueError("valor")
    base = F(valor) * FACTOR[de]
    todas = {u: float(base / FACTOR[u]) for u in ORDEN}
    todas["resultado"] = todas[a]
    return todas


def calcular(valor, de, a):
    """Potencia convertida de la unidad «de» a la unidad «a»."""
    return detalle(valor, de, a)["resultado"]
