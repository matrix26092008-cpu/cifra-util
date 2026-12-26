"""Conversión de iluminancia entre lux, kilolux, foot-candle (lumen por pie cuadrado) y phot.

Fuentes:
  BIPM, SI Brochure, tabla 4: lux = lm/m².
  NIST SP 811, apéndice B.8: «footcandle → lux 1.076 391 E+01», «lumen per square foot → lux 1.076 391 E+01»,
  «phot (ph) → lux 1.0 E+04», «foot (ft) → meter 3.048 E-01» (de ahí 1 fc = 1/0,3048² lx).
La misma lógica está en fabrica/calculadoras/iluminancia_conversion/puro.js.
"""
from fractions import Fraction as F

# lux que vale una unidad
FACTOR = {"lx": F(1), "klx": F(1000), "fc": 1 / F("0.3048") ** 2, "ph": F(10000)}
LIMITE = 1e12


def detalle(valor, de, a):
    if not isinstance(de, str) or de not in FACTOR:
        raise ValueError("de")
    if not isinstance(a, str) or a not in FACTOR:
        raise ValueError("a")
    if isinstance(valor, bool) or not isinstance(valor, (int, float)) or valor != valor or not 0 <= valor <= LIMITE:
        raise ValueError("valor")
    base = F(valor) * FACTOR[de]
    todas = {u: float(base / f) for u, f in FACTOR.items()}
    todas["resultado"] = todas[a]
    return todas


def calcular(valor, de, a):
    """Iluminancia convertida de la unidad «de» a la unidad «a»."""
    return detalle(valor, de, a)["resultado"]
