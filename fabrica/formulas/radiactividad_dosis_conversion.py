"""Conversión de unidades de actividad (Bq, Ci), dosis absorbida (Gy, rad) y dosis equivalente (Sv, rem).

Fuentes:
  NIST SP 811, apéndice B.8: «curie (Ci) → becquerel 3.7 E+10», «rad (absorbed dose) → gray 1.0 E-02»,
  «rem → sievert 1.0 E-02». NIST SP 811, tabla 9: «1 Ci = 3.7 x 10^10 Bq», «1 rad = 10−2 Gy», «1 rem = 10−2 Sv».
  BIPM, SI Brochure: becquerel, gray y sievert (tabla 4) y prefijos del SI.
Solo se convierte dentro de una misma magnitud.
La misma lógica está en fabrica/calculadoras/radiactividad_dosis_conversion/puro.js.
"""
from fractions import Fraction as F

# unidades de cada magnitud y cuántas unidades SI (Bq, Gy o Sv) vale una
CI = F(37) * 10**9
MAGNITUDES = {
    "actividad": {"Bq": F(1), "kBq": F(10**3), "MBq": F(10**6), "GBq": F(10**9),
                  "Ci": CI, "mCi": CI / 10**3, "uCi": CI / 10**6},
    "absorbida": {"Gy": F(1), "mGy": F(1, 10**3), "uGy": F(1, 10**6), "rad": F(1, 100), "mrad": F(1, 10**5)},
    "equivalente": {"Sv": F(1), "mSv": F(1, 10**3), "uSv": F(1, 10**6), "rem": F(1, 100), "mrem": F(1, 10**5)},
}
LIMITE = 1e18


def detalle(magnitud, valor, de, a):
    if not isinstance(magnitud, str) or magnitud not in MAGNITUDES:
        raise ValueError("magnitud")
    factor = MAGNITUDES[magnitud]
    if not isinstance(de, str) or de not in factor:
        raise ValueError("de")
    if not isinstance(a, str) or a not in factor:
        raise ValueError("a")
    if isinstance(valor, bool) or not isinstance(valor, (int, float)) or valor != valor or not 0 <= valor <= LIMITE:
        raise ValueError("valor")
    base = F(valor) * factor[de]
    todas = {u: float(base / f) for u, f in factor.items()}
    todas["resultado"] = todas[a]
    return todas


def calcular(magnitud, valor, de, a):
    """Valor convertido de la unidad «de» a la unidad «a», dentro de la misma magnitud."""
    return detalle(magnitud, valor, de, a)["resultado"]
