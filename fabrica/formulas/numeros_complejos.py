"""Números complejos z1 = a + bi, z2 = c + di: operaciones, módulo, argumento y forma polar.

  |z| = raíz(x² + y²);  arg z = atan2(y, x) en (−180°, 180°];  z = |z|·(cos φ + i·sin φ)
op: "forma" (solo z1), "suma", "resta", "producto", "cociente".
La misma lógica está en fabrica/calculadoras/numeros_complejos/puro.js.
"""
import math

_MAX = 1e9
_OPS = ("forma", "suma", "resta", "producto", "cociente")


def _num(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or abs(v) > _MAX:
        raise ValueError(campo)
    return v + 0.0


def _limpio(v, escala):
    """Quita restos de coma flotante de una resta que debía dar 0 (y el cero negativo)."""
    return 0.0 if abs(v) <= 1e-12 * escala else v + 0.0


def detalle(a=None, b=None, op="forma", c=None, d=None):
    op = str(op)
    if op not in _OPS:
        raise ValueError("op")
    a, b = _num(a, "a"), _num(b, "b")
    if op != "forma":
        c, d = _num(c, "c"), _num(d, "d")
    if op == "forma":
        x, y = a, b
    elif op in ("suma", "resta"):
        s = 1.0 if op == "suma" else -1.0
        x = _limpio(a + s * c, abs(a) + abs(c))
        y = _limpio(b + s * d, abs(b) + abs(d))
    elif op == "producto":
        x = _limpio(a * c - b * d, abs(a * c) + abs(b * d))
        y = _limpio(a * d + b * c, abs(a * d) + abs(b * c))
    else:
        den = c * c + d * d
        if den < 1e-18:
            raise ValueError("cero")
        x = _limpio(a * c + b * d, abs(a * c) + abs(b * d)) / den + 0.0
        y = _limpio(b * c - a * d, abs(b * c) + abs(a * d)) / den + 0.0
    mod = math.hypot(x, y)
    if mod == 0:
        grados = rad = None
    else:
        rad = math.atan2(y, x)
        grados = math.degrees(rad)
    return {"re": x, "im": y, "modulo": mod, "arg_grados": grados, "arg_rad": rad}


def calcular(a=None, b=None, op="forma", c=None, d=None):
    """Módulo del resultado."""
    return detalle(a, b, op, c, d)["modulo"]
