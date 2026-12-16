"""Índice de masa corporal (IMC) de adultos y categoría según la OMS.

Fuente oficial: Organización Mundial de la Salud (who.int).
  IMC = peso (kg) / altura² (m²)   https://www.who.int/news-room/fact-sheets/detail/obesity-and-overweight
  Adultos: bajo peso < 18,5; sobrepeso >= 25; obesidad >= 30   https://www.who.int/data/gho/data/themes/topics/topic-details/GHO/body-mass-index
Solo adultos (>= 18 años). Categoría: 0 bajo peso, 1 normal (18,5 a < 25), 2 sobrepeso (25 a < 30), 3 obesidad (>= 30).
"""


LB_KG = 0.45359237   # definición internacional de la libra
IN_CM = 2.54         # definición internacional de la pulgada


def detalle(peso, altura, edad, unidades="metrico"):
    """unidades «metrico» (kg y cm, por defecto) o «imperial» (peso en libras y altura en pulgadas totales)."""
    if unidades not in ("metrico", "imperial"):
        raise ValueError("unidades no admitidas")
    if unidades == "imperial":
        peso, altura = peso * LB_KG, altura * IN_CM
    if not (peso > 0 and 20 <= peso <= 500 and 100 <= altura <= 250 and edad == int(edad) and 18 <= edad <= 120):
        raise ValueError("entrada fuera de rango")
    imc = round(peso * 10000 / (altura * altura), 9)
    cat = 0 if imc < 18.5 else 1 if imc < 25 else 2 if imc < 30 else 3
    h2 = altura * altura / 10000
    return {"imc": imc, "categoria": cat, "peso_min": 18.5 * h2, "peso_max": 25 * h2,
            "peso_min_lb": 18.5 * h2 / LB_KG, "peso_max_lb": 25 * h2 / LB_KG}


def calcular(peso, altura, edad, unidades="metrico"):
    """IMC en kg/m²."""
    return detalle(peso, altura, edad, unidades)["imc"]
