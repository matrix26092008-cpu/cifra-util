"""Distribución geométrica: X = número del ensayo en el que sale el primer éxito (k = 1, 2, ...).

  P(X = k) = (1 − p)^(k − 1) · p
  P(X <= k) = 1 − (1 − p)^k; P(X >= k) = (1 − p)^(k − 1)
  media = 1/p; varianza = (1 − p)/p²
NIST Dataplot cuenta fracasos antes del primer éxito (x = k − 1): media (1 − p)/p, misma desviación.
La misma lógica está en fabrica/calculadoras/distribucion_geometrica/puro.js.
"""
import math


def _num(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v):
        raise ValueError(campo)
    return v


def detalle(p=None, k=None):
    p = _num(p, "p")
    if not 0.000001 <= p <= 1:
        raise ValueError("p")
    k = _num(k, "k")
    if k != int(k) or not 1 <= k <= 1000000:
        raise ValueError("k")
    k = int(k)
    q = 1 - p
    exacta = q ** (k - 1) * p
    var = q / (p * p)
    return {"resultado": exacta, "exacta": exacta, "como_mucho": 1 - q ** k, "al_menos": q ** (k - 1),
            "media": 1 / p, "varianza": var, "desviacion": math.sqrt(var), "fracasos_media": q / p}


def calcular(p=None, k=None):
    """P(X = k)."""
    return detalle(p, k)["resultado"]
