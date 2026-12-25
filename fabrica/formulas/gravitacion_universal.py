"""Ley de la gravitación universal: F = G·m1·m2/r².

modo indica qué se calcula: f (fuerza), r (distancia entre centros) o m (la segunda masa).
Masas en kg, r en m, f en newtons. G es la constante de gravitación (CODATA, NIST).
La misma lógica está en fabrica/calculadoras/gravitacion_universal/puro.js.
"""
import math

G = 6.67430e-11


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


def detalle(modo=None, m1=None, m2=None, r=None, f=None):
    if modo not in ("f", "r", "m"):
        raise ValueError("modo")
    m1 = _num(m1, "m1", 1e45)
    if modo == "f":
        m2, r = _num(m2, "m2", 1e45), _num(r, "r", 1e30)
        fuerza = G * m1 * m2 / (r * r)
    elif modo == "r":
        m2, fuerza = _num(m2, "m2", 1e45), _num(f, "f", 1e60)
        r = math.sqrt(G * m1 * m2 / fuerza)
    else:
        r, fuerza = _num(r, "r", 1e30), _num(f, "f", 1e60)
        m2 = fuerza * r * r / (G * m1)
    res = {"f": fuerza, "r": r, "m": m2}[modo]
    if not all(math.isfinite(x) and x > 0 for x in (res, fuerza, m2, r)):
        raise ValueError("rango")
    return {"resultado": res, "fuerza": fuerza, "masa2": m2, "distancia": r,
            "campo": G * m1 / (r * r), "fuerza_doble": fuerza / 4}


def calcular(modo=None, m1=None, m2=None, r=None, f=None):
    """La magnitud que pide modo."""
    return detalle(modo, m1, m2, r, f)["resultado"]
