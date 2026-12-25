"""Recta de regresión por mínimos cuadrados (y sobre x) y coeficiente de correlación lineal de Pearson.

  x̄ = Σx/n; ȳ = Σy/n
  Sxx = Σ(x − x̄)²; Syy = Σ(y − ȳ)²; Sxy = Σ(x − x̄)(y − ȳ)
  pendiente b = Sxy/Sxx; ordenada a = ȳ − b·x̄; y = a + b·x
  r = Sxy/√(Sxx·Syy) (sin definir si todas las y son iguales); r² = r·r
Entrada: «datos», lista de 2 a 500 pares [x, y]; «x0» opcional para estimar y.
La misma lógica está en fabrica/calculadoras/regresion_lineal_correlacion/puro.js.
"""
import math

MAX_DATOS = 500
MAX_ABS = 1e9


def _ok(x):
    return not isinstance(x, bool) and isinstance(x, (int, float)) and math.isfinite(x) and abs(x) <= MAX_ABS


def detalle(datos=None, x0=None):
    if not isinstance(datos, (list, tuple)) or not 2 <= len(datos) <= MAX_DATOS:
        raise ValueError("datos")
    for p in datos:
        if not isinstance(p, (list, tuple)) or len(p) != 2 or not (_ok(p[0]) and _ok(p[1])):
            raise ValueError("datos")
    if x0 == "":
        x0 = None
    if x0 is not None:
        try:
            x0 = float(x0)
        except (TypeError, ValueError):
            raise ValueError("x0")
        if not _ok(x0):
            raise ValueError("x0")
    xs = [float(p[0]) for p in datos]
    ys = [float(p[1]) for p in datos]
    if min(xs) == max(xs):
        raise ValueError("x_constante")
    n = len(xs)
    mx = math.fsum(xs) / n
    my = math.fsum(ys) / n
    sxx = math.fsum((x - mx) * (x - mx) for x in xs)
    if min(ys) == max(ys):
        my, syy, sxy = ys[0], 0.0, 0.0
    else:
        syy = math.fsum((y - my) * (y - my) for y in ys)
        sxy = math.fsum((x - mx) * (y - my) for x, y in zip(xs, ys))
    if sxx == 0:
        raise ValueError("x_constante")
    b = sxy / sxx + 0.0
    a = my - b * mx + 0.0
    if not (math.isfinite(a) and math.isfinite(b)):
        raise ValueError("x_constante")
    r = None
    if syy > 0:
        r = max(-1.0, min(1.0, sxy / (math.sqrt(sxx) * math.sqrt(syy)))) + 0.0
    return {"resultado": b, "pendiente": b, "ordenada": a, "r": r, "r2": None if r is None else r * r,
            "n": n, "media_x": mx, "media_y": my, "prediccion": None if x0 is None else a + b * x0}


def calcular(datos=None, x0=None):
    """Pendiente de la recta de regresión."""
    return detalle(datos, x0)["resultado"]
