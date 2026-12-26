"""Radiación del cuerpo negro: ley de desplazamiento de Wien y ley de Stefan-Boltzmann.

modo t: a partir de la temperatura t (K) da la longitud de onda del máximo (nm), la potencia por unidad de superficie
y la potencia total de una superficie a (m²). El resultado es la potencia por unidad de superficie (W/m²).
modo l: a partir de la longitud de onda del máximo l (nm) da la temperatura (K), que es el resultado.
Constantes CODATA (NIST): sigma = 5.670374419e-8 W m^-2 K^-4; b = 2.897771955e-3 m K.
La misma lógica está en fabrica/calculadoras/radiacion_cuerpo_negro/puro.js.
"""
import math

SIGMA = 5.670374419e-8
B_WIEN = 2.897771955e-3


def _num(x, campo, maximo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or v <= 0 or v > maximo:
        raise ValueError(campo)
    return v


def detalle(modo=None, t=None, l=None, a=None):
    if modo not in ("t", "l"):
        raise ValueError("modo")
    if modo == "t":
        temp = _num(t, "t", 1e9)
        lam = B_WIEN / temp * 1e9
    else:
        lam = _num(l, "l", 1e12)
        temp = B_WIEN / (lam * 1e-9)
        if temp > 1e9:
            raise ValueError("l")
    area = _num(a, "a", 1e30)
    exitancia = SIGMA * temp ** 4
    return {"resultado": exitancia if modo == "t" else temp, "temperatura": temp, "longitud_onda_nm": lam,
            "exitancia": exitancia, "potencia": exitancia * area}


def calcular(modo=None, t=None, l=None, a=None):
    """Potencia por unidad de superficie (modo t) o temperatura (modo l)."""
    return detalle(modo, t, l, a)["resultado"]
