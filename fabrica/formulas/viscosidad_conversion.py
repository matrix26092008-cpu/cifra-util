"""Conversión de viscosidad dinámica (Pa·s, mPa·s, P, cP, lbf·s/ft², lb/(ft·s)) y cinemática (m²/s, mm²/s, St, cSt, ft²/s).
No se pasa de una a otra (haría falta la densidad del fluido).

Fuentes: NIST SP 811, apéndice B.8 (poise 0,1 Pa·s; stokes 1 E-04 m²/s; pie 0,3048 m; libra y libra-fuerza) y tabla 10.
La misma lógica está en fabrica/calculadoras/viscosidad_conversion/puro.js.
"""
from fractions import Fraction as F

FAMILIAS = {'dinamica': ['Pa_s', 'mPa_s', 'P', 'cP', 'lbf_s_ft2', 'lb_ft_s'], 'cinematica': ['m2_s', 'mm2_s', 'St', 'cSt', 'ft2_s']}
# valor de cada unidad en la unidad SI de su familia
FACTOR = {
    'Pa_s': F(1),
    'mPa_s': F(1, 1000),
    'P': F(1, 10),
    'cP': F(1, 1000),
    'lbf_s_ft2': F("0.45359237") * F("9.80665") / F("0.3048") ** 2,
    'lb_ft_s': F("0.45359237") / F("0.3048"),
    'm2_s': F(1),
    'mm2_s': F(1, 10**6),
    'St': F(1, 10**4),
    'cSt': F(1, 10**6),
    'ft2_s': F("0.3048") ** 2,
}
LIMITE = 1e12


def detalle(valor, de, a):
    familia = next((f for f in FAMILIAS.values() if isinstance(de, str) and de in f), None)
    if familia is None:
        raise ValueError("de")
    if not isinstance(a, str) or a not in familia:
        raise ValueError("a")
    if isinstance(valor, bool) or not isinstance(valor, (int, float)) or not 0 <= valor <= LIMITE:
        raise ValueError("valor")
    base = F(valor) * FACTOR[de]
    todas = {u: float(base / FACTOR[u]) for u in familia}
    return {**todas, "resultado": todas[a], "todas": todas}


def calcular(valor, de, a):
    """Valor convertido de la unidad «de» a la unidad «a»."""
    return detalle(valor, de, a)["resultado"]
