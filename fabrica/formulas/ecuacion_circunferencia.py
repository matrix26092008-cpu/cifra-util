"""Ecuación de la circunferencia: de centro y radio a la forma general y al revés.

  (x − h)² + (y − k)² = r²      x² + y² + D·x + E·y + F = 0
  D = −2h, E = −2k, F = h² + k² − r²
  h = −D/2, k = −E/2, r = raíz(h² + k² − F)
Si h² + k² − F = 0 la ecuación es un solo punto y si es < 0 no hay puntos reales.
La misma lógica está en fabrica/calculadoras/ecuacion_circunferencia/puro.js.
"""
import math


def _num(x, campo, maximo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or abs(v) > maximo:
        raise ValueError(campo)
    return v


def detalle(modo="centro", h=None, k=None, r=None, D=None, E=None, F=None):
    if modo == "centro":
        h, k = _num(h, "h", 1e6), _num(k, "k", 1e6)
        r = _num(r, "r", 1e6)
        if r <= 0:
            raise ValueError("r")
        r2 = r * r
        D, E, F = -2 * h + 0.0, -2 * k + 0.0, h * h + k * k - r2 + 0.0
    elif modo == "general":
        D, E = _num(D, "D", 2e6), _num(E, "E", 2e6)
        F = _num(F, "F", 3e12)
        h, k = -D / 2 + 0.0, -E / 2 + 0.0
        r2 = h * h + k * k - F
        margen = 1e-12 * max(1.0, h * h + k * k, abs(F))
        if abs(r2) <= margen:
            raise ValueError("punto")
        if r2 < 0:
            raise ValueError("vacia")
        r = math.sqrt(r2)
    else:
        raise ValueError("modo")
    return {"resultado": r, "h": h, "k": k, "r": r, "r2": r2, "D": D, "E": E, "F": F}


def calcular(modo="centro", h=None, k=None, r=None, D=None, E=None, F=None):
    """Radio de la circunferencia."""
    return detalle(modo, h, k, r, D, E, F)["resultado"]
