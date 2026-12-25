"""Cantidad de movimiento (p = m · v) e impulso (F · t = Δp).

modo: p (cantidad de movimiento), m (masa), v (velocidad), j (impulso F·t) o f (fuerza media Δp/t).
m en kg, v en m/s, p y d (= Δp) en kg·m/s, f en N, t en s. v, p, f y d pueden ser negativas.
La misma lógica está en fabrica/calculadoras/cantidad_movimiento/puro.js.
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


def detalle(modo=None, p=None, m=None, v=None, f=None, t=None, d=None):
    if modo not in ("p", "m", "v", "j", "f"):
        raise ValueError("modo")
    momento = masa = vel = fuerza = tiempo = impulso = None
    if modo == "p":
        masa, vel = _num(m, "m", 1e9, True), _num(v, "v", 1e9)
        momento = masa * vel
    elif modo == "m":
        momento, vel = _num(p, "p", 1e18), _num(v, "v", 1e9)
        if vel == 0 or momento / vel <= 0:
            raise ValueError("signo")
        masa = momento / vel
    elif modo == "v":
        momento, masa = _num(p, "p", 1e18), _num(m, "m", 1e9, True)
        vel = momento / masa
    elif modo == "j":
        fuerza, tiempo = _num(f, "f", 1e12), _num(t, "t", 1e9, True)
        impulso = fuerza * tiempo
    else:
        impulso, tiempo = _num(d, "d", 1e18), _num(t, "t", 1e9, True)
        fuerza = impulso / tiempo
    res = {"p": momento, "m": masa, "v": vel, "j": impulso, "f": fuerza}[modo]
    return {"resultado": res, "momento": momento, "masa": masa, "velocidad": vel,
            "fuerza": fuerza, "tiempo": tiempo, "impulso": impulso}


def calcular(modo=None, p=None, m=None, v=None, f=None, t=None, d=None):
    """La magnitud que pide modo."""
    return detalle(modo, p, m, v, f, t, d)["resultado"]
