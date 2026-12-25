"""Conversión de energía entre J, kJ, Wh, kWh, cal, kcal, BTU y therm (CE y de EE. UU.).

Fuentes: NIST SP 811, apéndice B.8 y notas 9 y 24; Directiva 80/181/CEE (1 therm = 105,506 · 10^6 J).
Definiciones: caloría termoquímica = 4,184 J; BTU de la Tabla Internacional = 1055,05585262 J;
therm (CE) = 105 506 000 J; therm (EE. UU.) = 105 480 400 J.
Se distingue de energia_kcal_kj (solo kcal, kJ y kWh, orientada a alimentos).
"""
from fractions import Fraction as F

FACTOR = {
    "J": F(1),
    "kJ": F(1000),
    "Wh": F(3600),
    "kWh": F(3600000),
    "cal": F("4.184"),
    "kcal": F(4184),
    "BTU": F("1055.05585262"),
    "therm": F(105506000),
    "therm_us": F(105480400),
}
ORDEN = ("J", "kJ", "Wh", "kWh", "cal", "kcal", "BTU", "therm", "therm_us")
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
    """Valor convertido de la unidad «de» a la unidad «a»."""
    return detalle(valor, de, a)["resultado"]
