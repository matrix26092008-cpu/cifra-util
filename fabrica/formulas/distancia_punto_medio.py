"""Distancia entre dos puntos y punto medio del segmento, en el plano o en el espacio.

  d = raíz((x2 − x1)² + (y2 − y1)² + (z2 − z1)²)
  M = ((x1 + x2)/2, (y1 + y2)/2, (z1 + z2)/2)
En el plano z1 y z2 se dejan vacías (valen 0).
La misma lógica está en fabrica/calculadoras/distancia_punto_medio/puro.js.
"""
import math

_MAX = 1e6


def _num(x, campo, vacio=None):
    if x is None or x == "":
        if vacio is None:
            raise ValueError(campo)
        return vacio
    if isinstance(x, bool):
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or abs(v) > _MAX:
        raise ValueError(campo)
    return v


def detalle(x1=None, y1=None, x2=None, y2=None, z1="", z2=""):
    x1, y1 = _num(x1, "x1"), _num(y1, "y1")
    x2, y2 = _num(x2, "x2"), _num(y2, "y2")
    z1, z2 = _num(z1, "z1", 0.0), _num(z2, "z2", 0.0)
    dx, dy, dz = x2 - x1, y2 - y1, z2 - z1
    d = math.sqrt(dx * dx + dy * dy + dz * dz)
    return {"resultado": d, "distancia": d, "dx": dx, "dy": dy, "dz": dz,
            "mx": (x1 + x2) / 2, "my": (y1 + y2) / 2, "mz": (z1 + z2) / 2}


def calcular(x1=None, y1=None, x2=None, y2=None, z1="", z2=""):
    """Distancia entre los dos puntos."""
    return detalle(x1, y1, x2, y2, z1, z2)["resultado"]
