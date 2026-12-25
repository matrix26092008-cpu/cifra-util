"""Segunda ley de Newton (F = m · a) y peso (P = m · g).

modo indica qué se calcula: f (fuerza), m (masa), a (aceleración), p (peso) o mp (masa a partir del peso).
m en kg, a en m/s², f y p en newtons, g en m/s². f y a pueden ser negativas (sentido contrario).
La misma lógica está en fabrica/calculadoras/segunda_ley_newton/puro.js.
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


def detalle(modo=None, f=None, m=None, a=None, p=None, g=None):
    if modo not in ("f", "m", "a", "p", "mp"):
        raise ValueError("modo")
    g = _num(g, "g", 1000, True)
    fuerza = acel = None
    if modo == "f":
        masa, acel = _num(m, "m", 1e9, True), _num(a, "a", 1e9)
        fuerza = masa * acel
    elif modo == "a":
        fuerza, masa = _num(f, "f", 1e18), _num(m, "m", 1e9, True)
        acel = fuerza / masa
    elif modo == "m":
        fuerza, acel = _num(f, "f", 1e18), _num(a, "a", 1e9)
        if acel == 0 or fuerza / acel <= 0:
            raise ValueError("signo")
        masa = fuerza / acel
    elif modo == "p":
        masa = _num(m, "m", 1e9, True)
    else:
        masa = _num(p, "p", 1e12, True) / g
    peso = masa * g
    res = {"f": fuerza, "m": masa, "a": acel, "p": peso, "mp": masa}[modo]
    return {"resultado": res, "fuerza": fuerza, "masa": masa, "aceleracion": acel, "peso": peso}


def calcular(modo=None, f=None, m=None, a=None, p=None, g=None):
    """La magnitud que pide modo."""
    return detalle(modo, f, m, a, p, g)["resultado"]
