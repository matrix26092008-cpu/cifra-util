"""Ley de Snell: refracción de la luz al pasar de un medio a otro, con ángulo límite.

  n1 · sen θ1 = n2 · sen θ2        θc = arcsen(n2 / n1)  solo si n1 > n2
Ángulos en grados medidos desde la normal (0 a 90). Índices de refracción entre 1 y 10, los pone el usuario.
Si n1·sen θ1 > n2 hay reflexión total: «total» vale 1, «theta2» es None y «resultado» es el ángulo del rayo
reflejado (igual a θ1). La misma lógica está en fabrica/calculadoras/refraccion_snell/puro.js.
"""
import math


def _num(x, campo, minimo, maximo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or not minimo <= v <= maximo:
        raise ValueError(campo)
    return v


def detalle(n1=None, n2=None, ang=None):
    a = _num(n1, "n1", 1, 10)
    b = _num(n2, "n2", 1, 10)
    t = _num(ang, "ang", 0, 90)
    s = a * math.sin(t * math.pi / 180) / b
    total = 1 if s > 1 + 1e-12 else 0
    theta2 = None if total else math.asin(min(s, 1.0)) * 180 / math.pi
    critico = math.asin(b / a) * 180 / math.pi if a > b else None
    return {"resultado": t if total else theta2, "theta2": theta2, "total": total, "critico": critico,
            "desviacion": None if total else theta2 - t, "n1": a, "n2": b, "ang": t}


def calcular(n1=None, n2=None, ang=None):
    """Ángulo del rayo que sale en grados: el refractado o, con reflexión total, el reflejado."""
    return detalle(n1, n2, ang)["resultado"]
