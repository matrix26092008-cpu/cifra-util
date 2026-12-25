"""Conversión de par de apriete (momento de una fuerza) entre N·m, kgf·m, lbf·ft y lbf·in.

Fuentes: BIPM, folleto del SI, tabla 4 (newton metro); NIST SP 811, apéndice B.8
(kgf = 9,80665 N; lb = 0,45359237 kg; ft = 0,3048 m; 1 ft = 12 in).
"""
from fractions import Fraction as F

_LBFFT = F("0.45359237") * F("9.80665") * F("0.3048")
FACTOR = {
    "Nm": F(1),
    "kgfm": F("9.80665"),
    "lbfft": _LBFFT,
    "lbfin": _LBFFT / 12,
}
ORDEN = ("Nm", "kgfm", "lbfft", "lbfin")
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
