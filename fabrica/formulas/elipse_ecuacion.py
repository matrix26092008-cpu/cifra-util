"""Elipse de ejes paralelos a los ejes de coordenadas: semiejes, focos y excentricidad.

(x − h)²/p² + (y − k)²/q² = 1, con p y q > 0 (semiejes horizontal y vertical).
  a = máx(p, q), b = mín(p, q), c = √(a² − b²), e = c/a.
  Focos (h ∓ c, k) si p ≥ q; (h, k ∓ c) si q > p. Suma de distancias a los focos = 2a.
p y q entre 1e-6 y 1e6; h y k, 0 o de valor absoluto entre 1e-6 y 1e6.
La misma lógica está en fabrica/calculadoras/elipse_ecuacion/puro.js.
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


def detalle(h=None, k=None, p=None, q=None):
    h, k = _num(h, "h"), _num(k, "k")
    p, q = _num(p, "p"), _num(q, "q")
    if p <= 0:
        raise ValueError("p")
    if q <= 0:
        raise ValueError("q")
    a, b = max(p, q), min(p, q)
    c = math.sqrt((a - b) * (a + b))
    horizontal = p >= q
    return {"excentricidad": c / a, "a": a, "b": b, "c": c,
            "f1x": h - c if horizontal else h, "f1y": k if horizontal else k - c,
            "f2x": h + c if horizontal else h, "f2y": k if horizontal else k + c,
            "suma": 2 * a}


def calcular(h=None, k=None, p=None, q=None):
    """Excentricidad de la elipse."""
    return detalle(h, k, p, q)["excentricidad"]
