"""Relación cintura/altura (waist-to-height ratio) de adultos y categoría de adiposidad central según NICE.

Fuente oficial: NICE (National Institute for Health and Care Excellence, Reino Unido), guía NG246
«Overweight and obesity management», sección «Identifying and assessing overweight, obesity and central adiposity»:
  Box 1: se divide la cintura entre la altura en las mismas unidades (38 in / 67 in = 0,57; 96,5 cm / 170 cm = 0,57).
  1.9.14: adiposidad central saludable 0,4 a 0,49; aumentada 0,5 a 0,59; alta 0,6 o más (IMC < 35 kg/m², ambos sexos y todas las etnias).
  1.9.15: mantener la cintura por debajo de la mitad de la altura (relación < 0,5).
https://www.nice.org.uk/guidance/ng246/chapter/Identifying-and-assessing-overweight-obesity-and-central-adiposity
Categoría: 0 menos de 0,4 (la guía no define categoría), 1 saludable (0,4 a < 0,5), 2 aumentada (0,5 a < 0,6), 3 alta (>= 0,6).
Solo adultos (>= 18 años).
"""


def detalle(cintura, altura, edad):
    if not (40 <= cintura <= 250 and 100 <= altura <= 250 and edad == int(edad) and 18 <= edad <= 120):
        raise ValueError("entrada fuera de rango")
    r = round(cintura / altura, 9)
    cat = 0 if r < 0.4 else 1 if r < 0.5 else 2 if r < 0.6 else 3
    return {"ratio": r, "categoria": cat, "mitad_altura": altura / 2}


def calcular(cintura, altura, edad):
    """Relación cintura/altura (sin unidades)."""
    return detalle(cintura, altura, edad)["ratio"]
