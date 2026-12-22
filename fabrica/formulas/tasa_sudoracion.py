"""Tasa de sudoración y pérdida de masa corporal durante el ejercicio (kg y litros).

Publicación científica: McDermott BP et al. (2017), National Athletic Trainers' Association Position Statement:
Fluid Replacement for the Physically Active, J Athl Train 52(9):877-895, doi:10.4085/1062-6050-52.9.02 (PMC5634236).
  Sudor (L) = masa antes - masa después + líquido bebido - orina; tasa (L/h) = sudor / duración (h).
  Objetivo citado: no perder más del 2 % de la masa corporal.
"""


def detalle(peso_antes, peso_despues, liquido, orina, duracion):
    if not 30 <= peso_antes <= 300:
        raise ValueError("peso antes fuera de rango")
    if not 30 <= peso_despues <= 300:
        raise ValueError("peso después fuera de rango")
    if not 0 <= liquido <= 20:
        raise ValueError("líquido fuera de rango")
    if not 0 <= orina <= 5:
        raise ValueError("orina fuera de rango")
    if not 10 <= duracion <= 1440:
        raise ValueError("duración fuera de rango")
    sudor = round(peso_antes - peso_despues + liquido - orina, 9)
    if sudor < 0:
        raise ValueError("los datos dan un sudor negativo")
    perdida = round((peso_antes - peso_despues) / peso_antes * 100, 9)
    return {"tasa": sudor / (duracion / 60), "sudor": sudor, "perdida_pct": perdida, "supera": 1 if perdida > 2 else 0}


def calcular(peso_antes, peso_despues, liquido, orina, duracion):
    """Tasa de sudoración en litros por hora."""
    return detalle(peso_antes, peso_despues, liquido, orina, duracion)["tasa"]
