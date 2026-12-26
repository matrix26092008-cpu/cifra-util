"""Ecuación exponencial a·b^(k·x) + c = d resuelta con logaritmos.

  b^(k·x) = q, con q = (d − c)/a.  q > 0: x = ln q / (k·ln b).  q ≤ 0: sin solución real (b^(k·x) > 0 siempre).
  base = "num": b > 0 y b ≠ 1; base = "e": b = número e.  a ≠ 0 y k ≠ 0.
La misma lógica está en fabrica/calculadoras/ecuacion_exponencial/puro.js.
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


def detalle(a, c, d, k, b=None, base="num"):
    if base not in ("num", "e"):
        raise ValueError("base")
    a = _num(a, "a")
    if abs(a) < 1e-9:
        raise ValueError("a")
    if base == "e":
        b, lnb = math.e, 1.0
    else:
        b = _num(b, "b")
        if not (1e-6 <= b <= 1e6) or abs(b - 1) < 1e-6:
            raise ValueError("b")
        lnb = math.log(b)
    k = _num(k, "k")
    if not (1e-6 <= abs(k) <= 1e6):
        raise ValueError("k")
    c, d = _num(c, "c"), _num(d, "d")
    dif = d - c
    if abs(dif) <= 1e-12 * (abs(c) + abs(d)):
        dif = 0.0
    q = dif / a + 0.0
    x = lq = u = None
    if q > 0:
        tipo, n_sol = "unica", 1
        lq = math.log(q) + 0.0
        u = lq / lnb + 0.0
        x = u / k + 0.0
    else:
        tipo, n_sol = "sin_solucion", 0
    return {"resultado": q, "q": q, "tipo": tipo, "n_sol": n_sol, "base_b": b, "ln_q": lq, "ln_b": lnb, "u": u, "x": x}


def calcular(a, c, d, k, b=None, base="num"):
    """Valor de la potencia aislada, q = (d − c)/a: solo hay solución real si es positivo."""
    return detalle(a, c, d, k, b, base)["resultado"]
