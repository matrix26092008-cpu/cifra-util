"""Calor de cambio de estado: Q = m · L, despejando la magnitud que falte.

modo es la magnitud buscada: q (calor, kJ), m (masa, kg) o l (calor latente específico, kJ/kg). Se trabaja con
valores positivos (el calor absorbido al fundir o vaporizar es el mismo que se cede en el cambio inverso).
No incluye tablas de calores latentes: L lo escribe el usuario. Todos los valores, mayores que 0 y hasta 1e12.
La misma lógica está en fabrica/calculadoras/calor_latente_cambio_estado/puro.js.
"""
import math

MODOS = ("q", "m", "l")


def _num(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or v <= 0 or v > 1e12:
        raise ValueError(campo)
    return v


def detalle(modo=None, q=None, m=None, l=None):
    if modo not in MODOS:
        raise ValueError("modo")
    dados = {"q": q, "m": m, "l": l}
    x = {k: _num(dados[k], k) for k in MODOS if k != modo}
    if modo == "q":
        x["q"] = x["m"] * x["l"]
    elif modo == "m":
        x["m"] = x["q"] / x["l"]
    else:
        x["l"] = x["q"] / x["m"]
    if not all(math.isfinite(v) and v > 0 for v in x.values()):
        raise ValueError("rango")
    x["resultado"] = x[modo]
    x["julios"] = x["q"] * 1000
    return x


def calcular(modo=None, q=None, m=None, l=None):
    """La magnitud pedida en modo."""
    return detalle(modo, q, m, l)["resultado"]
