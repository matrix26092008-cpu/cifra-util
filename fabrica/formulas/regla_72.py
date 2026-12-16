"""Regla del 72: años aproximados para duplicar un capital, comparados con el cálculo exacto.

Fuente: Investor.gov (Comisión del Mercado de Valores de EE. UU., SEC), «What is compound interest?», apartado «Rule of 72»:
«Simply divide the number 72 by your investment's expected rate of return (interest rate)»; con un 9 % la inversión se duplica
«about every 8 years (72 divided by 9 equals 8)». https://www.investor.gov/additional-resources/information/youth/teachers-classroom-resources/what-compound-interest

    años (regla)  = 72 / r                      (r = tipo anual en %)
    años (exacto) = ln 2 / ln(1 + r/100)        (interés compuesto anual: (1 + r/100)^n = 2)
La regla es una aproximación; el cálculo exacto es la definición de duplicar con interés compuesto.
"""
import math

TABLA = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 15, 20)


def _exacto(r):
    return math.log(2) / math.log1p(r / 100)


def detalle(tasa):
    if isinstance(tasa, bool) or not isinstance(tasa, (int, float)) or not (0 < tasa <= 100):
        raise ValueError("tasa")
    aprox = 72 / tasa
    exacto = _exacto(tasa)
    return {"aproximado": aprox, "exacto": exacto, "diferencia": aprox - exacto,
            "tabla": [{"tasa": t, "aproximado": 72 / t, "exacto": _exacto(t)} for t in TABLA]}


def calcular(tasa):
    """Años para duplicar con la regla del 72."""
    return detalle(tasa)["aproximado"]
