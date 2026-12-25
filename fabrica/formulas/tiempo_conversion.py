"""Conversión de tiempo entre segundos, minutos, horas, días, semanas y años de 365 días.

Fuentes:
  BIPM, SI Brochure, tabla 8: «1 min = 60 s», «1 h = 60 min = 3600 s», «1 d = 24 h = 86 400 s».
  NIST SP 811, apéndice B.8: «year (365 days) → second: 3.153 6 E+07».
  29 CFR 778.105: «168 hours—seven consecutive 24-hour periods» (semana de 7 días).
La misma lógica está en fabrica/calculadoras/tiempo_conversion/puro.js.
"""
from fractions import Fraction as F

# segundos que vale una unidad
FACTOR = {
    "s": F(1),
    "min": F(60),
    "h": F(3600),
    "d": F(86400),
    "sem": F(604800),
    "a": F(31536000),
}
ORDEN = ("s", "min", "h", "d", "sem", "a")
LIMITE = 1e12


def detalle(valor, de, a):
    if not isinstance(de, str) or de not in FACTOR:
        raise ValueError("de")
    if not isinstance(a, str) or a not in FACTOR:
        raise ValueError("a")
    if isinstance(valor, bool) or not isinstance(valor, (int, float)) or valor != valor or not -LIMITE <= valor <= LIMITE:
        raise ValueError("valor")
    base = F(valor) * FACTOR[de]
    todas = {u: float(base / FACTOR[u]) for u in ORDEN}
    todas["resultado"] = todas[a]
    return todas


def calcular(valor, de, a):
    """Tiempo convertido de la unidad «de» a la unidad «a»."""
    return detalle(valor, de, a)["resultado"]
