"""Caída libre y lanzamiento vertical sin rozamiento del aire.

modo: altura (se conoce h y se cae desde el reposo), tiempo (se conoce t de caída desde el reposo) o
lanz (lanzamiento vertical desde la altura h0 con velocidad v0, positiva hacia arriba).
h y h0 en m, t en s, v0 en m/s, g en m/s². La misma lógica está en fabrica/calculadoras/caida_libre/puro.js.
"""
import math


def _num(x, campo, minimo, maximo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or v < minimo or v > maximo:
        raise ValueError(campo)
    return v


def detalle(modo=None, h=None, t=None, v0=None, h0=None, g=None):
    if modo not in ("altura", "tiempo", "lanz"):
        raise ValueError("modo")
    g = _num(g, "g", 1e-6, 1000)
    subida = 0.0
    if modo == "altura":
        h = _num(h, "h", 1e-9, 1e7)
        tiempo = math.sqrt(2 * h / g)
        vel = math.sqrt(2 * g * h)
        ini = maxima = h
        v0 = 0.0
        res = tiempo
    elif modo == "tiempo":
        tiempo = _num(t, "t", 1e-9, 1e5)
        h = g * tiempo * tiempo / 2
        vel = g * tiempo
        ini = maxima = h
        v0 = 0.0
        res = h
    else:
        v0 = _num(v0, "v0", -1e5, 1e5)
        ini = _num(h0, "h0", 0, 1e7)
        if ini == 0 and v0 <= 0:
            raise ValueError("suelo")
        vel = math.sqrt(v0 * v0 + 2 * g * ini)
        tiempo = (v0 + vel) / g if v0 >= 0 else 2 * ini / (vel - v0)
        subida = v0 / g if v0 > 0 else 0.0
        maxima = ini + (v0 * v0 / (2 * g) if v0 > 0 else 0.0)
        res = maxima
    return {"resultado": res, "tiempo": tiempo, "velocidad": vel, "altura_max": maxima,
            "t_subida": subida, "altura_ini": ini, "v0": v0}


def calcular(modo=None, h=None, t=None, v0=None, h0=None, g=None):
    """altura: tiempo de caída; tiempo: altura caída; lanz: altura máxima sobre el suelo."""
    return detalle(modo, h, t, v0, h0, g)["resultado"]
