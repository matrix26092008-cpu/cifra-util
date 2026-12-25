"""Conversión de aceleración entre m/s², km/h/s, ft/s², g (valor convencional) y gal.

Fuentes:
  BIPM, SI Brochure: «1 Gal = 1 cm/s2 = 10−2 m/s2»; valor convencional de la aceleración normal de la gravedad 980,665 cm/s².
  NIST SP 811, apéndice B.8: «acceleration of free fall, standard (gn) → m/s²: 9.806 65», «ft/s² → m/s²: 3.048 E-01»,
  «gal (Gal) → m/s²: 1.0 E-02», «km/h → m/s: 2.777 778 E-01» (1/3,6).
La misma lógica está en fabrica/calculadoras/aceleracion_conversion/puro.js.
"""
from fractions import Fraction as F

# m/s² que vale una unidad
FACTOR = {
    "m_s2": F(1),
    "km_h_s": F(5, 18),
    "ft_s2": F("0.3048"),
    "g": F("9.80665"),
    "Gal": F(1, 100),
}
ORDEN = ("m_s2", "km_h_s", "ft_s2", "g", "Gal")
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
    """Aceleración convertida de la unidad «de» a la unidad «a»."""
    return detalle(valor, de, a)["resultado"]
