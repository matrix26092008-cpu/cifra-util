"""Hipérbola con ejes paralelos a los de coordenadas: semidistancia focal, excentricidad, vértices, focos y asíntotas.

  eje «x»: (x − h)²/a² − (y − k)²/b² = 1 ; eje «y»: (y − k)²/a² − (x − h)²/b² = 1.
  c = √(a² + b²), e = c/a; asíntotas y − k = ±m(x − h), con m = b/a (eje x) o a/b (eje y).
La misma lógica está en fabrica/calculadoras/hiperbola_ecuacion/puro.js.
"""
import math


def _num(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        x = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(x) or (x != 0 and not 1e-6 <= abs(x) <= 1e6):
        raise ValueError(campo)
    return x + 0.0


def detalle(h=None, k=None, a=None, b=None, eje="x"):
    h, k, a, b = _num(h, "h"), _num(k, "k"), _num(a, "a"), _num(b, "b")
    if a <= 0:
        raise ValueError("a")
    if b <= 0:
        raise ValueError("b")
    if eje not in ("x", "y"):
        raise ValueError("eje")
    c = math.hypot(a, b)
    hor = eje == "x"
    m = b / a if hor else a / b
    return {"excentricidad": c / a, "a": a, "b": b, "c": c,
            "v1x": h - a if hor else h, "v1y": k if hor else k - a,
            "v2x": h + a if hor else h, "v2y": k if hor else k + a,
            "f1x": h - c if hor else h, "f1y": k if hor else k - c,
            "f2x": h + c if hor else h, "f2y": k if hor else k + c,
            "pendiente": m, "n1": k - m * h + 0.0, "n2": k + m * h + 0.0, "diferencia": 2 * a}


def calcular(h=None, k=None, a=None, b=None, eje="x"):
    """Excentricidad de la hipérbola."""
    return detalle(h, k, a, b, eje)["excentricidad"]
