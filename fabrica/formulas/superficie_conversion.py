"""Conversión de superficie entre m², hectáreas, km², pies², yardas², acres y millas² con definiciones exactas.

Fuentes:
  BOE, Real Decreto 2032/2009 (BOE-A-2010-927), tabla 6: «hectárea, ha: 1 ha = 1 hm² = 10⁴ m²».
  NIST SP 811, apéndice B.8: pie² = 0,09290304 m², yarda² = 0,8361274 m², milla² = 2,589988 km², hectárea = 10⁴ m².
  Legislation.gov.uk, Weights and Measures Act 1985, anexo 1 (parte VI): yarda = 0,9144 m; pie = 1/3 de yarda;
  acre = 4840 yardas cuadradas; milla cuadrada = 640 acres; pie cuadrado = 1/9 de yarda cuadrada.
El acre es el acre internacional (4840 yd² = 4046,8564224 m²). El acre «de agrimensor» de EE. UU. (NIST: 4046,873 m²) no se usa.
Todas las superficies se pasan por el metro cuadrado con factores exactos (fracciones).
"""
from fractions import Fraction as F

_YD2 = F("0.9144") ** 2
# metros cuadrados que vale una unidad
FACTOR = {
    "m2": F(1),
    "ha": F(10000),
    "km2": F(1000000),
    "ft2": F("0.3048") ** 2,
    "yd2": _YD2,
    "ac": 4840 * _YD2,
    "mi2": (1760 * F("0.9144")) ** 2,
}
ORDEN = ("m2", "ha", "km2", "ft2", "yd2", "ac", "mi2")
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
    """Superficie convertida de la unidad «de» a la unidad «a»."""
    return detalle(valor, de, a)["resultado"]
