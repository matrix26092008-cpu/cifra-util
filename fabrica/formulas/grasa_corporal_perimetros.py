"""Porcentaje de grasa corporal por perímetros (método de la Marina de EE. UU., Hodgdon y Beckett, 1984).

Fuentes (Naval Health Research Center, San Diego), medidas en cm:
  Informe 84-11 (hombres, DTIC ADA143890): densidad = -0,19077·log10(abdomen II - cuello) + 0,15456·log10(altura) + 1,0324
  Informe 84-29 (mujeres, DTIC ADA146456): densidad = -0,35004·log10(abdomen I + cadera - cuello) + 0,22100·log10(altura) + 1,29579
  En ambos: % grasa = 100·(4,95 / densidad - 4,50) (Siri, 1961).
Abdomen II: a la altura del ombligo. Abdomen I: anchura mínima, a medio camino entre xifoides y ombligo.
Solo adultos (>= 18 años). Se rechazan resultados fuera de 2 a 60 %.
"""
import math


def detalle(sexo, altura, cuello, abdomen, edad, cadera=0):
    if sexo not in ("hombre", "mujer"):
        raise ValueError("sexo no válido")
    if not (120 <= altura <= 230 and 20 <= cuello <= 70 and 40 <= abdomen <= 200
            and edad == int(edad) and 18 <= edad <= 99):
        raise ValueError("entrada fuera de rango")
    if sexo == "mujer":
        if not 50 <= cadera <= 200:
            raise ValueError("cadera fuera de rango")
        c = abdomen + cadera - cuello
        a, b, k = 0.35004, 0.22100, 1.29579
    else:
        c = abdomen - cuello
        a, b, k = 0.19077, 0.15456, 1.0324
    if c <= 0:
        raise ValueError("el cuello no puede medir más que el resto")
    d = -a * math.log10(c) + b * math.log10(altura) + k
    g = 100 * (4.95 / d - 4.50)
    if not 2 <= g <= 60:
        raise ValueError("resultado fuera del rango utilizable")
    return {"grasa": g, "densidad": d, "resto": 100 - g}


def calcular(sexo, altura, cuello, abdomen, edad, cadera=0):
    """Porcentaje de grasa corporal estimado."""
    return detalle(sexo, altura, cuello, abdomen, edad, cadera)["grasa"]
