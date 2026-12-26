"""Momento de inercia de cuerpos sencillos alrededor de un eje dado: I = k·m·d².

forma (k; qué es d): "punto" (1; distancia al eje), "varilla_centro" (1/12; longitud),
"varilla_extremo" (1/3; longitud), "disco" (1/2; radio), "esfera" (2/5; radio; esfera maciza).
La misma lógica está en fabrica/calculadoras/momento_inercia/puro.js.
"""
import math

COEF = {"punto": 1.0, "varilla_centro": 1.0 / 12, "varilla_extremo": 1.0 / 3, "disco": 0.5, "esfera": 0.4}


def _num(v, nombre):
    if isinstance(v, bool) or v is None or v == "":
        raise ValueError(nombre)
    try:
        v = float(v)
    except (TypeError, ValueError):
        raise ValueError(nombre)
    if not math.isfinite(v) or not 0 < v <= 1e6:
        raise ValueError(nombre)
    return v


def detalle(forma="disco", m=None, d=None):
    if forma not in COEF:
        raise ValueError("forma")
    m = _num(m, "m")
    d = _num(d, "d")
    k = COEF[forma]
    return {"i": k * m * d * d, "k": k}


def calcular(forma="disco", m=None, d=None):
    return detalle(forma, m, d)["i"]
