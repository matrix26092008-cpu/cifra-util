"""Conversión de velocidad angular entre rpm, rad/s, °/s y Hz (revoluciones por segundo).

Fuentes:
  NIST SP 811, apéndice B.8: «revolution per minute (r/min) → radian per second: 1.047 198 E-01»; §8.1 (r/s y r/min).
  BIPM, SI Brochure: «1° = (π/180) rad»; frecuencia en Hz y frecuencia angular en rad/s difieren en un factor 2π.
La misma lógica está en fabrica/calculadoras/velocidad_angular_conversion/puro.js.
"""
import math

# revoluciones por segundo que vale una unidad
FACTOR = {
    "rpm": 1 / 60,
    "rad_s": 1 / (2 * math.pi),
    "deg_s": 1 / 360,
    "hz": 1.0,
}
ORDEN = ("rpm", "rad_s", "deg_s", "hz")
LIMITE = 1e12


def detalle(valor, de, a):
    if not isinstance(de, str) or de not in FACTOR:
        raise ValueError("de")
    if not isinstance(a, str) or a not in FACTOR:
        raise ValueError("a")
    if isinstance(valor, bool) or not isinstance(valor, (int, float)) or valor != valor or not -LIMITE <= valor <= LIMITE:
        raise ValueError("valor")
    base = valor * FACTOR[de]
    todas = {u: float(base / FACTOR[u]) for u in ORDEN}
    todas["resultado"] = todas[a]
    return todas


def calcular(valor, de, a):
    """Velocidad angular convertida de la unidad «de» a la unidad «a»."""
    return detalle(valor, de, a)["resultado"]
