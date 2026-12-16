"""Conversión entre l/100 km, km/l y millas por galón de EE. UU. (mpg).

Fuente: NIST SP 811, apéndice B.8 (factores de conversión): 1 mi = 1,609 344 km (exacto), 1 gal (EE. UU.) = 3,785 411 784 L
(231 in³, NIST Handbook 44, apéndice C), «mile per gallon (U.S.) → kilometer per liter: 4,251 437 E−01» y
«liter per 100 kilometer (L/100 km): divide 235.215 by number of miles per gallon».
    1 mpg = 1,609344 / 3,785411784 km/l = 0,425 143 707… km/l
    l/100 km = 100 / (km/l) = 235,214 583… / mpg
"""
from fractions import Fraction as F

KM_POR_MILLA = F("1.609344")
LITROS_POR_GALON = F("3.785411784")
KML_POR_MPG = KM_POR_MILLA / LITROS_POR_GALON
UNIDADES = ("l100", "kml", "mpg")


def detalle(de, valor, a=None):
    if de not in UNIDADES:
        raise ValueError("de")
    if isinstance(valor, bool) or not isinstance(valor, (int, float)) or not 0 < valor <= 1e6:
        raise ValueError("valor")
    v = F(valor)
    kml = {"l100": 100 / v, "kml": v, "mpg": v * KML_POR_MPG}[de]
    return {"l100": float(100 / kml), "kml": float(kml), "mpg": float(kml / KML_POR_MPG)}


def calcular(de, valor, a):
    """Consumo convertido de la unidad «de» a «a» (l100, kml o mpg)."""
    if a not in UNIDADES:
        raise ValueError("a")
    return detalle(de, valor, a)[a]
