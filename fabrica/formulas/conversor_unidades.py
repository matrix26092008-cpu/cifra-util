"""Conversor de unidades de longitud, masa, volumen y temperatura con definiciones exactas.

Fuentes:
  BIPM, «The International System of Units (SI)», 9.ª edición (2019, v4.01 2026), https://doi.org/10.59161/AUEZ1291:
  el metro, el kilogramo y el kelvin quedan definidos fijando c = 299 792 458 m/s, h = 6,626 070 15·10⁻³⁴ J s y
  k = 1,380 649·10⁻²³ J/K; la temperatura Celsius es t/°C = T/K − 273,15.
  NIST Handbook 44 (2023), Apéndice C, y NIST SP 811, apéndices B.8 y B.9 (conversiones exactas de las unidades usuales):
    1 in = 0,0254 m; 1 ft = 0,3048 m; 1 yd = 0,9144 m; 1 mi = 1609,344 m (acuerdo internacional de 1959);
    1 lb = 0,453 592 37 kg; 1 oz = 1/16 lb; 1 gal (EE. UU.) = 231 in³ = 3,785 411 784 L; 1 qt = 1/4 gal; 1 fl oz = 1/128 gal;
    t(°F) = 1,8·t(°C) + 32.
Todas las equivalencias de longitud, masa y volumen son factores exactos respecto a metro, kilogramo y litro.
"""
from fractions import Fraction as F

_LIB = F("0.45359237")
_GAL = F("3.785411784")
# factor a la unidad base (m, kg, L) de cada unidad
UNIDADES = {
    "longitud": {"mm": F(1, 1000), "cm": F(1, 100), "m": F(1), "km": F(1000),
                 "in": F("0.0254"), "ft": F("0.3048"), "yd": F("0.9144"), "mi": F("1609.344")},
    "masa": {"mg": F(1, 10**6), "g": F(1, 1000), "kg": F(1), "t": F(1000), "oz": _LIB / 16, "lb": _LIB},
    "volumen": {"mL": F(1, 1000), "L": F(1), "m3": F(1000),
                "floz": _GAL / 128, "qt": _GAL / 4, "gal": _GAL},
    "temperatura": {"C": None, "K": None, "F": None},
}


def detalle(magnitud, valor, de, a):
    if magnitud not in UNIDADES:
        raise ValueError("magnitud")
    tabla = UNIDADES[magnitud]
    if de not in tabla:
        raise ValueError("de")
    if a not in tabla:
        raise ValueError("a")
    if isinstance(valor, bool) or not isinstance(valor, (int, float)) or valor != valor or abs(valor) > 1e15:
        raise ValueError("valor")
    v = F(valor)
    if magnitud == "temperatura":
        kelvin = {"K": v, "C": v + F("273.15"), "F": (v - 32) / F("1.8") + F("273.15")}[de]
        if kelvin < 0:
            raise ValueError("valor")
        fuera = lambda k: {"K": k, "C": k - F("273.15"), "F": (k - F("273.15")) * F("1.8") + 32}
        todas = {u: float(x) for u, x in fuera(kelvin).items()}
    else:
        if v < 0:
            raise ValueError("valor")
        base = v * tabla[de]
        todas = {u: float(base / f) for u, f in tabla.items()}
    return {"resultado": todas[a], "todas": todas}


def calcular(magnitud, valor, de, a):
    """Valor convertido de la unidad «de» a la unidad «a»."""
    return detalle(magnitud, valor, de, a)["resultado"]
