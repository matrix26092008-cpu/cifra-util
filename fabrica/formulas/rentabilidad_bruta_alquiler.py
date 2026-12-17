"""Rentabilidad bruta del alquiler de una vivienda: alquiler anual dividido entre el precio.

Fuente (España): Banco de España, Documento Ocasional n.º 2432 (16/10/2024), «El mercado del alquiler de vivienda residencial
en España: evolución reciente, determinantes e indicadores de esfuerzo», apartado 3.3 y anexo A.4: la rentabilidad bruta del
alquiler (RBA) «se define como la ratio entre el alquiler medio anual y el precio medio de la vivienda». El propio documento
aclara que es una primera aproximación, «no ajustada por riesgo» y que «no tiene en cuenta ni los gastos asociados al alquiler
ni su tratamiento fiscal».
https://www.bde.es/f/webbe/SES/Secciones/Publicaciones/PublicacionesSeriadas/DocumentosOcasionales/24/Fich/do2432.pdf

    alquiler_anual = alquiler_mensual · 12           rentabilidad_bruta = alquiler_anual / precio · 100
    años de alquiler para igualar el precio = precio / alquiler_anual  (el inverso de la ratio, también aritmética)

La misma lógica está en fabrica/calculadoras/rentabilidad_bruta_alquiler/puro.js.
"""
VARIACIONES = (-20, -10, 0, 10, 20)


def _num(x, campo):
    if isinstance(x, bool) or not isinstance(x, (int, float)) or x != x:
        raise ValueError(campo)
    return x


def detalle(alquiler_mensual, precio):
    a = _num(alquiler_mensual, "alquiler_mensual")
    p = _num(precio, "precio")
    if not (0 < a <= 1e6):
        raise ValueError("alquiler_mensual")
    if not (0 < p <= 1e9):
        raise ValueError("precio")
    anual = a * 12
    return {"alquiler_anual": anual, "rentabilidad_bruta": anual / p * 100, "anios_igualar_precio": p / anual,
            "escenarios": [{"variacion": v, "precio": p * (1 + v / 100), "rentabilidad": anual / (p * (1 + v / 100)) * 100}
                           for v in VARIACIONES]}


def calcular(alquiler_mensual, precio):
    """Rentabilidad bruta anual en %."""
    return detalle(alquiler_mensual, precio)["rentabilidad_bruta"]
