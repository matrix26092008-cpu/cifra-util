"""Crecimiento y decrecimiento exponencial con tasa porcentual constante por periodo.

  N = N0·(1 + r)^t   (crecimiento)        N = N0·(1 − r)^t   (decrecimiento)
  tiempo de duplicación = ln 2 / ln(1 + r);   semivida = ln 2 / −ln(1 − r)   (no existen si r = 0: None)
r se introduce en % por periodo y t en esos mismos periodos (puede no ser entero).
La misma lógica está en fabrica/calculadoras/crecimiento_exponencial/puro.js.
"""
import math

_MAX = 1e300


def _num(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or v < 0:
        raise ValueError(campo)
    return v


def detalle(n0=None, r=None, t=None, tipo="crece"):
    if tipo not in ("crece", "decrece"):
        raise ValueError("tipo")
    n0 = _num(n0, "n0")
    if n0 <= 0 or n0 > 1e15:
        raise ValueError("n0")
    r = _num(r, "r")
    if (tipo == "crece" and r > 1000) or (tipo == "decrece" and r >= 100):
        raise ValueError("r")
    t = _num(t, "t")
    if t > 1000:
        raise ValueError("t")
    paso = math.log1p(r / 100 if tipo == "crece" else -r / 100)
    if math.log(n0) + t * paso > math.log(_MAX):
        raise ValueError("grande")
    factor = 1 + r / 100 if tipo == "crece" else 1 - r / 100
    n = n0 * factor ** t
    return {"resultado": n, "cambio": n - n0, "factor": factor, "multiplicador": factor ** t,
            "tiempo": math.log(2) / abs(paso) if r > 0 else None}


def calcular(n0=None, r=None, t=None, tipo="crece"):
    """Cantidad final N."""
    return detalle(n0, r, t, tipo)["resultado"]
