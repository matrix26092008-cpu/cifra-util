"""Conversión de energía entre kilocalorías (kcal), kilojulios (kJ) y kilovatios hora (kWh).

Fuentes:
  NIST SP 811, apéndice B.8: «calorie th (cal th) → joule: 4.184 E+00» y «kilocalorie th (kcal th) → joule: 4.184 E+03»
  (caloría termoquímica, exacta); «kilowatt hour (kW·h) → joule: 3.6 E+06» y «→ megajoule: 3.6 E+00».
  Reglamento (UE) n.º 1169/2011, anexos XIV y XV: el valor energético de un alimento se declara en kJ y kcal y se calcula
  con factores por nutriente (p. ej. grasas 37 kJ/g – 9 kcal/g), no multiplicando por 4,184; por eso la cifra de una
  etiqueta puede diferir ligeramente de la conversión exacta de la otra unidad.
Todo se pasa por el julio con factores exactos (fracciones): 1 kcal = 4184 J, 1 kJ = 1000 J, 1 kWh = 3 600 000 J.
La misma lógica está en fabrica/calculadoras/energia_kcal_kj/puro.js.
"""
from fractions import Fraction as F

FACTOR = {"kcal": F(4184), "kj": F(1000), "kwh": F(3600000)}   # julios que vale una unidad
ORDEN = ("kcal", "kj", "kwh")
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
    """Energía convertida de la unidad «de» a la unidad «a»."""
    return detalle(valor, de, a)["resultado"]
