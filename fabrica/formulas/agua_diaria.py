"""Ingesta adecuada (AI) de agua total según EFSA.

EFSA Panel on Dietetic Products, Nutrition and Allergies (2010). Scientific Opinion on Dietary Reference Values for water.
EFSA Journal 8(3):1459. https://doi.org/10.2903/j.efsa.2010.1459
Agua total (bebidas, agua de grifo y humedad de los alimentos), en mL/día: 1-<2 años 1100-1200; 2-3 años 1300; 4-8 años 1600;
9-13 años 2100 niños y 1900 niñas; desde 14 años 2500 hombres y 2000 mujeres; lactancia +700.
Condiciones de temperatura moderada y actividad física moderada (PAL 1,6).
"""


def detalle(edad, sexo, situacion="ninguna"):
    if not (sexo in ("hombre", "mujer") and situacion in ("ninguna", "lactancia")
            and edad == int(edad) and 1 <= edad <= 110):
        raise ValueError("entrada fuera de rango")
    if situacion != "ninguna" and not (sexo == "mujer" and edad >= 14):
        raise ValueError("lactancia solo desde los 14 años")
    if edad == 1:
        lo, hi = 1100, 1200
    elif edad <= 3:
        lo = hi = 1300
    elif edad <= 8:
        lo = hi = 1600
    elif edad <= 13:
        lo = hi = 2100 if sexo == "hombre" else 1900
    else:
        lo = hi = 2500 if sexo == "hombre" else 2000
    extra = {"ninguna": 0, "lactancia": 700}[situacion]
    return {"ml_min": lo + extra, "ml_max": hi + extra}


def calcular(edad, sexo, situacion="ninguna"):
    """Ingesta adecuada de agua total en mL/día (el valor menor del intervalo)."""
    return detalle(edad, sexo, situacion)["ml_min"]
