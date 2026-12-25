"""Conversión de caudal volumétrico entre m³/s, m³/h, L/s, L/min, galones de EE. UU. e imperiales por minuto y ft³/min.

Fuentes:
  NIST SP 811, apéndice B.8: «cubic foot per minute → m³/s 4.719 474 E-04», «gallon (U.S.) per minute → L/s 6.309 020 E-02»,
  «gallon [Canadian and U.K. (Imperial)] → L 4.546 09 E+00».
  NIST Handbook 44, apéndice C: 1 gal (EE. UU.) = 231 in³. BOE, Real Decreto 2032/2009: m³, litro, minuto y hora.
Todos los caudales se pasan por el m³/s con factores exactos (fracciones).
"""
from fractions import Fraction as F

_GAL_US = F("3.785411784") / 1000
_GAL_IMP = F("4.54609") / 1000
# m³/s que vale una unidad
FACTOR = {
    "m3_s": F(1),
    "m3_h": F(1, 3600),
    "l_s": F(1, 1000),
    "l_min": F(1, 60000),
    "gpm_us": _GAL_US / 60,
    "gpm_imp": _GAL_IMP / 60,
    "cfm": F("0.3048") ** 3 / 60,
}
ORDEN = ("m3_s", "m3_h", "l_s", "l_min", "gpm_us", "gpm_imp", "cfm")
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
    """Caudal convertido de la unidad «de» a la unidad «a»."""
    return detalle(valor, de, a)["resultado"]
