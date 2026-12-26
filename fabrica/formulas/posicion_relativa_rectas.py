"""Posición relativa de dos rectas en el plano: secantes, paralelas o coincidentes, punto de corte y ángulo.

Rectas a1·x + b1·y + c1 = 0 y a2·x + b2·y + c2 = 0 (en cada una, a y b no nulos a la vez).
  det = a1·b2 − a2·b1;  si det ≠ 0:  x = (b1·c2 − b2·c1)/det,  y = (a2·c1 − a1·c2)/det.
  ángulo agudo = atan2(|det|, |a1·a2 + b1·b2|) en grados (0 si son paralelas o coincidentes).
  posicion: 1 secantes, 0 paralelas distintas, 2 coincidentes.
Cada dato es 0 o de valor absoluto entre 1e-6 y 1e6.
La misma lógica está en fabrica/calculadoras/posicion_relativa_rectas/puro.js.
"""
import math


def _num(v, campo):
    if v is None or v == "" or isinstance(v, bool):
        raise ValueError(campo)
    try:
        x = float(v)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(x) or (x != 0 and not 1e-6 <= abs(x) <= 1e6):
        raise ValueError(campo)
    return x + 0.0


def _resta(p, q):
    """p − q, con 0 cuando la diferencia es solo error de redondeo."""
    d = p - q
    return 0.0 if abs(d) <= 1e-12 * (abs(p) + abs(q)) else d


def detalle(a1=None, b1=None, c1=None, a2=None, b2=None, c2=None):
    a1, b1, c1 = _num(a1, "a1"), _num(b1, "b1"), _num(c1, "c1")
    a2, b2, c2 = _num(a2, "a2"), _num(b2, "b2"), _num(c2, "c2")
    if a1 == 0 and b1 == 0:
        raise ValueError("recta1")
    if a2 == 0 and b2 == 0:
        raise ValueError("recta2")
    det = _resta(a1 * b2, a2 * b1)
    r = {"angulo": 0.0, "posicion": 1, "det": det, "x": None, "y": None}
    if det != 0:
        r["x"] = _resta(b1 * c2, b2 * c1) / det + 0.0
        r["y"] = _resta(a2 * c1, a1 * c2) / det + 0.0
        r["angulo"] = math.degrees(math.atan2(abs(det), abs(_resta(a1 * a2, -b1 * b2))))
    else:
        iguales = _resta(a1 * c2, a2 * c1) == 0 and _resta(b1 * c2, b2 * c1) == 0
        r["posicion"] = 2 if iguales else 0
    return r


def calcular(a1=None, b1=None, c1=None, a2=None, b2=None, c2=None):
    """Ángulo agudo entre las dos rectas, en grados."""
    return detalle(a1, b1, c1, a2, b2, c2)["angulo"]
