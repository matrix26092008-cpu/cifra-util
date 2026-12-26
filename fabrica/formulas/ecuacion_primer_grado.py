"""Ecuación de primer grado con la incógnita en los dos miembros.

  a·x + b = c·x + d  →  A·x = B, con A = a − c y B = d − b.
  A ≠ 0: una solución x = B/A.  A = 0 y B = 0: infinitas soluciones.  A = 0 y B ≠ 0: ninguna.
Datos entre −10⁹ y 10⁹. La misma lógica está en fabrica/calculadoras/ecuacion_primer_grado/puro.js.
"""
import math


def _num(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not (math.isfinite(v) and abs(v) <= 1e9):
        raise ValueError(campo)
    return v


def _resta(p, q):
    """p − q, con 0 si la diferencia es solo error de redondeo."""
    d = p - q
    return 0.0 if abs(d) <= 1e-12 * (abs(p) + abs(q)) else d


def detalle(a, b, c, d):
    a, b, c, d = _num(a, "a"), _num(b, "b"), _num(c, "c"), _num(d, "d")
    A = _resta(a, c) + 0.0
    B = _resta(d, b) + 0.0
    x = miembro = None
    if A != 0:
        tipo, n_sol = "unica", 1
        x = B / A + 0.0
        miembro = a * x + b + 0.0
    elif B == 0:
        tipo, n_sol = "infinitas", -1
    else:
        tipo, n_sol = "sin_solucion", 0
    return {"resultado": A, "coef": A, "termino": B, "tipo": tipo, "n_sol": n_sol, "x": x, "miembro": miembro}


def calcular(a, b, c, d):
    """Coeficiente de x tras agrupar (a − c): si es 0, no hay solución única."""
    return detalle(a, b, c, d)["resultado"]
