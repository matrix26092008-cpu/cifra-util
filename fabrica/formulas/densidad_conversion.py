"""Conversión de densidad entre kg/m³, g/cm³, kg/L, lb/ft³, lb/in³ y lb/gal (EE. UU. e imperial).

Fuentes:
  NIST SP 811, apéndice B.8: «pound per cubic foot → 1.601 846 E+01», «pound per cubic inch → 2.767 990 E+04»,
  «pound per gallon (Imperial) → 9.977 637 E+01», «pound per gallon (U.S.) → 1.198 264 E+02» (kg/m³).
  NIST Handbook 44, apéndice C: 1 gal (EE. UU.) = 231 in³; 1 lb = 0,453 592 37 kg. BOE, RD 2032/2009: densidad en kg/m³.
Todas las densidades se pasan por el kg/m³ con factores exactos (fracciones).
"""
from fractions import Fraction as F

_LB = F("0.45359237")
# kg/m³ que vale una unidad
FACTOR = {
    "kg_m3": F(1),
    "g_cm3": F(1000),
    "kg_l": F(1000),
    "lb_ft3": _LB / F("0.3048") ** 3,
    "lb_in3": _LB / F("0.0254") ** 3,
    "lb_gal_us": _LB / (F("3.785411784") / 1000),
    "lb_gal_imp": _LB / (F("4.54609") / 1000),
}
ORDEN = ("kg_m3", "g_cm3", "kg_l", "lb_ft3", "lb_in3", "lb_gal_us", "lb_gal_imp")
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
    """Densidad convertida de la unidad «de» a la unidad «a»."""
    return detalle(valor, de, a)["resultado"]
