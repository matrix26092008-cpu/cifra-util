"""Conversión de velocidad entre km/h, mph, m/s y nudos con definiciones exactas.

Fuentes:
  BOE, Real Decreto 2032/2009 (BOE-A-2010-927), tablas 6 y 8: 1 h = 3600 s; 1 milla náutica = 1852 m; 1 kn = (1852/3600) m/s.
  BIPM, «The International System of Units (SI)», 9.ª edición, tabla 8: «1 nautical mile = 1852 m», «knot: 1 nautical mile per hour = (1852/3600) m/s».
  NIST SP 811, apéndice B.8: 1 mi/h = 0,447 04 m/s (exacto) = 1,609 344 km/h; 1 nudo = 0,514 444 m/s.
  Legislation.gov.uk, Weights and Measures Act 1985, anexo 1 (partes IV y VI): milla = 1760 yardas; yarda = 0,9144 m (1760 · 0,9144 = 1609,344 m).
Todas las velocidades se pasan por el metro por segundo con factores exactos.
"""
from fractions import Fraction as F

# metros por segundo que vale una unidad
FACTOR = {"kmh": F(1000, 3600), "mph": F("1609.344") / 3600, "ms": F(1), "kn": F(1852, 3600)}
ORDEN = ('kmh', 'mph', 'ms', 'kn')
LIMITE = 1e9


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
