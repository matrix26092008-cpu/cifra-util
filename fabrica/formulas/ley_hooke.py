"""Ley de Hooke (F = k · x) y energía elástica (E = ½ · k · x²) de un muelle ideal.

modo indica qué se calcula: f (fuerza, N), k (constante, N/m) o x (alargamiento, m).
f y x pueden ser negativas (compresión o sentido contrario); k es siempre positiva.
La misma lógica está en fabrica/calculadoras/ley_hooke/puro.js.
"""
import math


def _num(x, campo, maximo, positivo=False):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or abs(v) > maximo or (positivo and v <= 0):
        raise ValueError(campo)
    return v


def detalle(modo=None, f=None, k=None, x=None):
    if modo not in ("f", "k", "x"):
        raise ValueError("modo")
    if modo == "f":
        constante, largo = _num(k, "k", 1e9, True), _num(x, "x", 1e6)
        fuerza = constante * largo
    elif modo == "k":
        fuerza, largo = _num(f, "f", 1e15), _num(x, "x", 1e6)
        if largo == 0 or fuerza / largo <= 0:
            raise ValueError("signo")
        constante = fuerza / largo
    else:
        fuerza, constante = _num(f, "f", 1e15), _num(k, "k", 1e9, True)
        largo = fuerza / constante
    energia = 0.5 * constante * largo * largo
    res = {"f": fuerza, "k": constante, "x": largo}[modo]
    return {"resultado": res, "fuerza": fuerza, "constante": constante, "x": largo, "energia": energia}


def calcular(modo=None, f=None, k=None, x=None):
    """La magnitud que pide modo."""
    return detalle(modo, f, k, x)["resultado"]
