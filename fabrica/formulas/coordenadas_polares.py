"""Paso de coordenadas cartesianas a polares y al revés, en grados o radianes.

  r = √(x² + y²), θ = atan2(y, x), con θ en (−180°, 180°]
  x = r·cos θ,   y = r·sin θ,      con r ≥ 0
modo: "polar" (de x, y a r, θ) o "cartesianas" (de r, a a x, y). unidad del ángulo a: "grados" o "rad".
En el origen no hay un ángulo único: se devuelve 0 y la marca origen = 1.
La misma lógica está en fabrica/calculadoras/coordenadas_polares/puro.js.
"""
import math


def _num(v, nombre, tope):
    if isinstance(v, bool) or v is None or v == "":
        raise ValueError(nombre)
    try:
        v = float(v)
    except (TypeError, ValueError):
        raise ValueError(nombre)
    if not math.isfinite(v) or abs(v) > tope:
        raise ValueError(nombre)
    return v + 0.0


def detalle(modo="polar", unidad="grados", x=None, y=None, r=None, a=None):
    if modo not in ("polar", "cartesianas"):
        raise ValueError("modo")
    if unidad not in ("grados", "rad"):
        raise ValueError("unidad")
    if modo == "polar":
        x = _num(x, "x", 1e9)
        y = _num(y, "y", 1e9)
        r = math.hypot(x, y)
        rad = math.atan2(y, x) if r else 0.0
        if rad <= -math.pi:
            rad = math.pi
        grados = math.degrees(rad)
    else:
        r = _num(r, "r", 1e9)
        if r < 0:
            raise ValueError("r")
        a = _num(a, "a", 1e6)
        rad = math.radians(a) if unidad == "grados" else a
        grados = a if unidad == "grados" else math.degrees(a)
        x = r * math.cos(rad)
        y = r * math.sin(rad)
        x = 0.0 if abs(x) <= 1e-9 * r else x
        y = 0.0 if abs(y) <= 1e-9 * r else y
    g360 = math.fmod(grados, 360.0)
    if g360 < 0:
        g360 += 360.0
    if g360 >= 360.0 - 1e-9:
        g360 = 0.0
    return {"x": x, "y": y, "r": r, "grados": grados, "radianes": rad, "grados_360": g360 + 0.0,
            "origen": 1 if r == 0 else 0}


def calcular(modo="polar", unidad="grados", x=None, y=None, r=None, a=None):
    """Número principal: r al pasar a polares; x al pasar a cartesianas."""
    d = detalle(modo, unidad, x, y, r, a)
    return d["r"] if modo == "polar" else d["x"]
