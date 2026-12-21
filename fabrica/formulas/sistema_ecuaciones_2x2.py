"""Sistema de dos ecuaciones lineales con dos incógnitas y ecuación de primer grado.

  sistema   a1·x + b1·y = c1 ;  a2·x + b2·y = c2
            det = a1·b2 − a2·b1 ; si det ≠ 0: x = (c1·b2 − c2·b1)/det, y = (a1·c2 − a2·c1)/det (regla de Cramer).
            Si det = 0: sin solución (rectas paralelas o una igualdad imposible 0 = c) o infinitas soluciones.
  ecuacion  a·x + b = c ; si a ≠ 0, x = (c − b)/a ; si a = 0: infinitas (b = c) o ninguna (b ≠ c).
Coeficientes entre −10⁹ y 10⁹. La misma lógica está en fabrica/calculadoras/sistema_ecuaciones_2x2/puro.js.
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


def detalle(modo, a1=None, b1=None, c1=None, a2=None, b2=None, c2=None, a=None, b=None, c=None):
    if modo == "ecuacion":
        a, b, c = _num(a, "a"), _num(b, "b"), _num(c, "c")
        n = _resta(c, b)
        x = None
        if a != 0:
            tipo, x = "unica", n / a + 0.0
        else:
            tipo = "infinitas" if n == 0 else "sin_solucion"
        return {"resultado": a, "tipo": tipo, "x": x, "y": None, "det": a, "det_x": n, "det_y": None}
    if modo != "sistema":
        raise ValueError("modo")
    a1, b1, c1 = _num(a1, "a1"), _num(b1, "b1"), _num(c1, "c1")
    a2, b2, c2 = _num(a2, "a2"), _num(b2, "b2"), _num(c2, "c2")
    det = _resta(a1 * b2, a2 * b1)
    dx = _resta(c1 * b2, c2 * b1)
    dy = _resta(a1 * c2, a2 * c1)
    x = y = None
    if det != 0:
        tipo, x, y = "unica", dx / det + 0.0, dy / det + 0.0
    elif (a1 == 0 and b1 == 0 and c1 != 0) or (a2 == 0 and b2 == 0 and c2 != 0):
        tipo = "sin_solucion"
    elif (a1 == 0 and b1 == 0) or (a2 == 0 and b2 == 0):
        tipo = "infinitas"
    else:
        tipo = "infinitas" if dx == 0 and dy == 0 else "sin_solucion"
    return {"resultado": det, "tipo": tipo, "x": x, "y": y, "det": det, "det_x": dx, "det_y": dy}


def calcular(modo, a1=None, b1=None, c1=None, a2=None, b2=None, c2=None, a=None, b=None, c=None):
    """Determinante del sistema (o el coeficiente a en la ecuación de primer grado)."""
    return detalle(modo, a1, b1, c1, a2, b2, c2, a, b, c)["resultado"]
