"""Ecuación de segundo grado a·x² + b·x + c = 0 (a ≠ 0).

Fuente: currículo oficial de Matemáticas de cada país (p. ej. Real Decreto 217/2022, ESO, BOE-A-2022-4975, «ecuaciones
cuadráticas»). Método estándar (fórmula general, deducida completando el cuadrado):
  discriminante  D = b² − 4ac
  x = (−b ± √D) / (2a)          si D ≥ 0  (una raíz doble si D = 0)
  si D < 0 no hay soluciones reales; las complejas son  −b/(2a) ± i·√(−D)/(2|a|)
  vértice de la parábola: x_v = −b/(2a),  y_v = c − b²/(4a)
x1 ≤ x2. La misma lógica está en fabrica/calculadoras/ecuacion_segundo_grado/puro.js.
"""
import math

_LIMITE = 1e6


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


def detalle(a=None, b=None, c=None):
    a, b, c = _num(a, "a"), _num(b, "b"), _num(c, "c")
    if a == 0:
        raise ValueError("a")
    D = b * b - 4 * a * c
    xv = -b / (2 * a)
    yv = c - b * b / (4 * a)
    if D >= 0:
        r = math.sqrt(D)
        x1, x2 = sorted([(-b - r) / (2 * a), (-b + r) / (2 * a)])
        n, im = (1 if D == 0 else 2), 0.0
    else:
        x1 = x2 = None
        n, im = 0, math.sqrt(-D) / (2 * abs(a))
    return {"discriminante": D, "n_soluciones": n, "x1": x1, "x2": x2, "parte_real": xv, "parte_imaginaria": im,
            "vertice_x": xv, "vertice_y": yv}


def calcular(a=None, b=None, c=None):
    """Discriminante b² − 4ac."""
    return detalle(a, b, c)["discriminante"]
