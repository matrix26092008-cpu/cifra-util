"""Metabolismo basal (Mifflin-St Jeor) y gasto energético total orientativo.

Mifflin MD, St Jeor ST, Hill LA, Scott BJ, Daugherty SA, Koh YO (1990). Am J Clin Nutr 51(2):241-247.
https://doi.org/10.1093/ajcn/51.2.241   Hombres: 10·kg + 6,25·cm − 5·edad + 5; mujeres: 10·kg + 6,25·cm − 5·edad − 161.
(muestra de 19 a 78 años). Gasto total = metabolismo basal × nivel de actividad física (PAL), con los intervalos de
FAO/WHO/UNU (2001), Human energy requirements, tabla 5.3: sedentario/ligero 1,40-1,69; activo/moderado 1,70-1,99;
vigoroso 2,00-2,40. https://www.fao.org/4/y5686e/y5686e07.htm
"""
PAL = {"sed": (1.40, 1.69), "act": (1.70, 1.99), "vig": (2.00, 2.40)}


LB_KG = 0.45359237   # definición internacional de la libra
IN_CM = 2.54         # definición internacional de la pulgada


def detalle(peso, altura, edad, sexo, unidades="metrico"):
    """unidades «metrico» (kg y cm, por defecto) o «imperial» (peso en libras y altura en pulgadas totales)."""
    if unidades not in ("metrico", "imperial"):
        raise ValueError("unidades no admitidas")
    if unidades == "imperial":
        peso, altura = peso * LB_KG, altura * IN_CM
    if not (sexo in ("hombre", "mujer") and 20 <= peso <= 400 and 100 <= altura <= 250
            and edad == int(edad) and 19 <= edad <= 78):
        raise ValueError("entrada fuera de rango")
    tmb = 10 * peso + 6.25 * altura - 5 * edad + (5 if sexo == "hombre" else -161)
    d = {"tmb": tmb}
    for k, (a, b) in PAL.items():
        d[k + "_min"] = tmb * a
        d[k + "_max"] = tmb * b
    return d


def calcular(peso, altura, edad, sexo, unidades="metrico"):
    """Metabolismo basal en kcal/día."""
    return detalle(peso, altura, edad, sexo, unidades)["tmb"]
