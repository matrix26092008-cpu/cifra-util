"""Conversión entre l/100 km, km/l y millas por galón imperial (mpg, Reino Unido).

Fuente: Weights and Measures Act 1985, anexo 1 (legislation.gov.uk): «Mile = 1760 yards», «YARD = 0.9144 metre»
(luego 1 milla = 1609,344 m exactos) y «GALLON = 4.54609 cubic decimetres» (= litros).
    1 mpg = 1,609344 / 4,54609 km/l = 0,354 006… km/l
    l/100 km = 100 / (km/l) = 282,480 936… / mpg
"""
from fractions import Fraction as F

KM_POR_MILLA = F("1.609344")
LITROS_POR_GALON = F("4.54609")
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
    """Consumo convertido de la unidad «de» a «a» (l100, kml o mpg imperial)."""
    if a not in UNIDADES:
        raise ValueError("a")
    return detalle(de, valor, a)[a]
