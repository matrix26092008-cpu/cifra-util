"""Cuerpo que parte del reposo sobre un plano inclinado con rozamiento.

m en kg, ang en grados (0 a 89), mus y muk coeficientes estático y cinético (muk <= mus), g en m/s²,
l distancia recorrida sobre el plano en m. Si m·g·sen θ <= mus·N el cuerpo no se mueve.
La misma lógica está en fabrica/calculadoras/plano_inclinado_rozamiento/puro.js.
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


def detalle(m=None, ang=None, mus=None, muk=None, g=None, l=None):
    m = _num(m, "m", 1e-9, 1e9)
    ang = _num(ang, "ang", 0, 89)
    mus = _num(mus, "mus", 0, 10)
    muk = _num(muk, "muk", 0, 10)
    if muk > mus:
        raise ValueError("muk_mayor")
    g = _num(g, "g", 1e-6, 1000)
    l = _num(l, "l", 1e-9, 1e7)
    r = math.radians(ang)
    px = m * g * math.sin(r)
    normal = m * g * math.cos(r)
    maximo = mus * normal
    quieto = px <= maximo * (1 + 1e-12)
    roz = px if quieto else muk * normal
    a = 0.0 if quieto else (px - roz) / m
    tiempo = vel = None
    if not quieto:
        tiempo = math.sqrt(2 * l / a)
        vel = math.sqrt(2 * a * l)
    return {"resultado": a, "peso": m * g, "px": px, "normal": normal, "roz_max": maximo, "rozamiento": roz,
            "quieto": quieto, "tiempo": tiempo, "velocidad": vel, "angulo_limite": math.degrees(math.atan(mus))}


def calcular(m=None, ang=None, mus=None, muk=None, g=None, l=None):
    """Aceleración del cuerpo (m/s²), positiva pendiente abajo."""
    return detalle(m, ang, mus, muk, g, l)["resultado"]
