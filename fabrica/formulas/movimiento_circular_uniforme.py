"""Movimiento circular uniforme: velocidad angular y lineal, periodo, frecuencia y aceleración centrípeta.

dato indica qué magnitud se conoce además del radio r (m): w (rad/s), v (m/s), per (periodo, s) o hz (frecuencia, Hz).
m (kg) es opcional: si se da, se calcula también la fuerza centrípeta F = m·a.
La misma lógica está en fabrica/calculadoras/movimiento_circular_uniforme/puro.js.
"""
import math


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


def detalle(dato=None, r=None, w=None, v=None, per=None, hz=None, m=None):
    if dato not in ("w", "v", "per", "hz"):
        raise ValueError("dato")
    r = _num(r, "r", 1e15)
    if dato == "w":
        omega = _num(w, "w", 1e12)
    elif dato == "v":
        omega = _num(v, "v", 1e12) / r
    elif dato == "per":
        omega = 2 * math.pi / _num(per, "per", 1e15)
    else:
        omega = 2 * math.pi * _num(hz, "hz", 1e12)
    masa = None if m is None or m == "" else _num(m, "m", 1e30)
    ac = omega * omega * r
    res = {"resultado": ac, "omega": omega, "velocidad": omega * r, "periodo": 2 * math.pi / omega,
           "frecuencia": omega / (2 * math.pi), "aceleracion": ac,
           "fuerza": None if masa is None else masa * ac}
    if not all(x is None or (math.isfinite(x) and x > 0) for x in res.values()):
        raise ValueError("rango")
    return res


def calcular(dato=None, r=None, w=None, v=None, per=None, hz=None, m=None):
    """La aceleración centrípeta, en m/s²."""
    return detalle(dato, r, w, v, per, hz, m)["resultado"]
