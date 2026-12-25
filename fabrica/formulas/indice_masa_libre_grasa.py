"""Índice de masa libre de grasa (FFMI) y su valor normalizado a 1,80 m.

Fuente: Kouri EM, Pope HG Jr, Katz DL, Oliva P. Clin J Sport Med. 1995;5(4):223-228. DOI 10.1097/00042752-199510000-00003.
  FFMI = masa libre de grasa (kg) / altura (m)^2
  FFMI normalizado = FFMI + 6,3 · (1,80 - altura en m)   (constante según el resumen publicado)
La muestra fue de deportistas varones. Solo adultos (>= 18 años).
"""


def detalle(peso, altura, grasa, edad):
    if not (30 <= peso <= 300 and 120 <= altura <= 230 and 2 <= grasa <= 70
            and edad == int(edad) and 18 <= edad <= 99):
        raise ValueError("entrada fuera de rango")
    h = altura / 100
    magra = peso * (1 - grasa / 100)
    i = magra / (h * h)
    return {"ffmi": i, "ffmi_normalizado": i + 6.3 * (1.80 - h), "masa_magra": magra, "masa_grasa": peso - magra}


def calcular(peso, altura, grasa, edad):
    """FFMI (kg/m²), sin normalizar."""
    return detalle(peso, altura, grasa, edad)["ffmi"]
