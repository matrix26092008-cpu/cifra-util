"""Conversión de fuerza entre newton, kilonewton, kilogramo-fuerza (kilopondio), libra-fuerza y dina.

Fuentes:
  BOE, Real Decreto 2032/2009 (BOE-A-2010-927), tabla 3, y BIPM, SI Brochure, tabla 4: fuerza en newton (N = kg·m·s⁻²).
  NIST SP 811, apéndice B.8: «dyne (dyn) → newton: 1.0 E-05», «kilogram-force (kgf) → newton: 9.806 65 E+00»,
  «pound-force (lbf) → newton: 4.448 222 E+00»; nota 23: el valor exacto es 4.448 221 615 260 5 N.
Todas las fuerzas se pasan por el newton con factores exactos (fracciones).
"""
from fractions import Fraction as F

_G = F("9.80665")
# newtons que vale una unidad
FACTOR = {
    "N": F(1),
    "kN": F(1000),
    "kgf": _G,
    "lbf": F("0.45359237") * _G,
    "dyn": F(1, 100000),
}
ORDEN = ("N", "kN", "kgf", "lbf", "dyn")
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
    """Fuerza convertida de la unidad «de» a la unidad «a»."""
    return detalle(valor, de, a)["resultado"]
