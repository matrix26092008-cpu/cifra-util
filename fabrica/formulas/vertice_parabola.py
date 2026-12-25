"""Vértice de la parábola y = a·x² + b·x + c (a ≠ 0) y ecuación a partir del vértice y un punto.

  modo "abc":      h = −b/(2a),  k = c − b²/(4a)
  modo "vertice":  a = (py − k)/(px − h)²,  b = −2·a·h,  c = a·h² + k
  Forma canónica:  y = a(x − h)² + k. Eje de simetría x = h. Mínimo si a > 0, máximo si a < 0.
La misma lógica está en fabrica/calculadoras/vertice_parabola/puro.js.
"""
import math

_LIMITE = 1e4


def _num(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not (math.isfinite(v) and abs(v) <= _LIMITE):
        raise ValueError(campo)
    return v


def detalle(modo="abc", a=None, b=None, c=None, h=None, k=None, px=None, py=None):
    if modo == "abc":
        a, b, c = _num(a, "a"), _num(b, "b"), _num(c, "c")
        if abs(a) < 1e-6:
            raise ValueError("a")
        h = -b / (2 * a)
        k = c - b * b / (4 * a)
    elif modo == "vertice":
        h, k, px, py = _num(h, "h"), _num(k, "k"), _num(px, "px"), _num(py, "py")
        if abs(px - h) < 1e-3:
            raise ValueError("px")
        if abs(py - k) < 1e-3:
            raise ValueError("py")
        a = (py - k) / ((px - h) * (px - h))
        b = -2 * a * h
        c = a * h * h + k
    else:
        raise ValueError("modo")
    return {"vertice_x": h + 0.0, "vertice_y": k + 0.0, "a": a, "b": b + 0.0, "c": c + 0.0,
            "es_minimo": 1 if a > 0 else 0}


def calcular(**entrada):
    """Abscisa del vértice (eje de simetría)."""
    return detalle(**entrada)["vertice_x"]
