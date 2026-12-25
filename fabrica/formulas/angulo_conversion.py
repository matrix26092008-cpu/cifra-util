"""Conversión de ángulos entre grados, radianes, múltiplos de π, gradianes (gon) y grados-minutos-segundos.

  1° = (π/180) rad; 1 gon = (π/200) rad = 0,9°; 1′ = (1/60)°; 1″ = (1/60)′
de: "grados", "rad", "pirad" (valor × π rad), "gon" o "gms" (campos g, m, s y signo "+"/"-").
La misma lógica está en fabrica/calculadoras/angulo_conversion/puro.js.
"""
import math

_MAX = 1e6  # grados
_UNIDADES = ("grados", "rad", "pirad", "gon", "gms")


def _num(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v):
        raise ValueError(campo)
    return v + 0.0


def _r(v, n):
    f = 10.0 ** n
    return math.floor(v * f + 0.5) / f + 0.0


def detalle(de="grados", valor=None, g=None, m=None, s=None, signo="+"):
    de = str(de)
    if de not in _UNIDADES:
        raise ValueError("de")
    if de == "gms":
        g = _num(g, "g")
        if g < 0 or g != math.floor(g) or g > _MAX:
            raise ValueError("g")
        m = _num(m, "m")
        if m < 0 or m >= 60 or m != math.floor(m):
            raise ValueError("m")
        s = _num(s, "s")
        if s < 0 or s >= 60:
            raise ValueError("s")
        if signo not in ("+", "-"):
            raise ValueError("signo")
        grados = g + m / 60 + s / 3600
        if signo == "-":
            grados = -grados + 0.0
        campo = "g"
    else:
        v = _num(valor, "valor")
        campo = "valor"
        if de == "grados":
            grados = v
        elif de == "rad":
            grados = v * 180 / math.pi
        elif de == "pirad":
            grados = v * 180
        else:
            grados = v * 9 / 10
    if abs(grados) > _MAX:
        raise ValueError(campo)
    # Grados, minutos y segundos (segundos a 4 decimales, con acarreo).
    total = _r(abs(grados) * 3600, 4)
    gg = math.floor(total / 3600)
    mm = math.floor((total - gg * 3600) / 60)
    ss = _r(total - gg * 3600 - mm * 60, 4)
    vuelta = math.fmod(grados, 360)
    if vuelta < 0:
        vuelta += 360
    if vuelta >= 360 - 1e-9 or vuelta < 1e-9:
        vuelta = 0.0
    return {"grados": grados, "rad": grados * math.pi / 180, "pirad": grados / 180,
            "gon": grados * 10 / 9, "gms_g": gg, "gms_m": mm, "gms_s": ss,
            "negativo": 1 if grados < 0 and total > 0 else 0, "en_vuelta": vuelta}


def calcular(de="grados", valor=None, g=None, m=None, s=None, signo="+"):
    """El ángulo en grados decimales."""
    return detalle(de, valor, g, m, s, signo)["grados"]
