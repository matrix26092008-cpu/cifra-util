"""Tiro parabólico sin rozamiento, con altura inicial: alcance, tiempo de vuelo y altura máxima.

  vx = v0·cos θ    vy = v0·sin θ    y(t) = h + vy·t − ½·g·t²
El proyectil cae al suelo (y = 0). θ entre −90° y 90° (0 = lanzamiento horizontal).
La misma lógica está en fabrica/calculadoras/tiro_parabolico/puro.js.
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


def detalle(v0=None, ang=None, h=None, g=None):
    v0 = _num(v0, "v0", 0, 1e6)
    ang = _num(ang, "ang", -90, 90)
    h = _num(h, "h", 0, 1e9)
    g = _num(g, "g", 1e-6, 1e6)
    rad = ang * math.pi / 180
    vx = 0.0 if abs(ang) == 90 else v0 * math.cos(rad)
    vy = v0 * math.sin(rad)
    raiz = math.sqrt(vy * vy + 2 * g * h)
    # raíz positiva de ½·g·t² − vy·t − h = 0, en la forma que no resta números casi iguales
    t = (vy + raiz) / g if vy >= 0 else 2 * h / (raiz - vy)
    ts = vy / g if vy > 0 else 0.0
    H = h + (vy * vy / (2 * g) if vy > 0 else 0.0)
    return {"resultado": vx * t, "R": vx * t, "t": t, "H": H, "ts": ts,
            "vf": math.sqrt(vx * vx + raiz * raiz), "vx": vx, "vy": vy}


def calcular(v0=None, ang=None, h=None, g=None):
    """Alcance horizontal."""
    return detalle(v0, ang, h, g)["resultado"]
