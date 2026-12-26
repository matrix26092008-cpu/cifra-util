"""Peso en la Tierra, la Luna y los planetas: P = m · g.

Gravedades en m/s²: NASA/NSSDC, «Planetary Fact Sheet - Metric» (última actualización 13/11/2026, leída el
26/12/2026), https://nssdc.gsfc.nasa.gov/planetary/factsheet/ . Según sus notas, es la gravedad en el ecuador con el
efecto de la rotación; en los gigantes, al nivel de 1 bar. La masa (kg) no cambia de un cuerpo a otro.
La misma lógica está en fabrica/calculadoras/peso_gravedad_planetas/puro.js.
"""
import math

GRAVEDAD = {
    "mercurio": 3.7,
    "venus": 8.9,
    "tierra": 9.8,
    "luna": 1.6,
    "marte": 3.7,
    "jupiter": 23.1,
    "saturno": 9.0,
    "urano": 8.7,
    "neptuno": 11.0,
}


def detalle(m=None, cuerpo=None):
    if cuerpo not in GRAVEDAD:
        raise ValueError("cuerpo")
    if isinstance(m, bool) or m is None or m == "":
        raise ValueError("m")
    try:
        masa = float(m)
    except (TypeError, ValueError):
        raise ValueError("m")
    if not math.isfinite(masa) or masa <= 0 or masa > 1e12:
        raise ValueError("m")
    g, gt = GRAVEDAD[cuerpo], GRAVEDAD["tierra"]
    p = masa * g
    return {"resultado": p, "p": p, "g": g, "m": masa, "p_tierra": masa * gt,
            "proporcion": g / gt, "kg_balanza": p / gt}


def calcular(m=None, cuerpo=None):
    """Peso en newtons en el cuerpo elegido."""
    return detalle(m, cuerpo)["resultado"]
