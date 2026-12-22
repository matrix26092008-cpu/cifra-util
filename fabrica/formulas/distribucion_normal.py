"""Distribución normal N(μ, σ): P(X ≤ x), P(a ≤ X ≤ b) y tipificación.

  z = (x − μ) / σ;  P(X ≤ x) = Φ(z) = erfc(−z/√2) / 2
  P(a ≤ X ≤ b) = Φ((b − μ)/σ) − Φ((a − μ)/σ)
σ > 0, a <= b, todos los valores entre −1e9 y 1e9.
La misma lógica está en fabrica/calculadoras/distribucion_normal/puro.js.
"""
import math


def _num(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or abs(v) > 1e9:
        raise ValueError(campo)
    return v


def _phi(z):
    return 0.5 * math.erfc(-z / math.sqrt(2))


def detalle(mu=None, sigma=None, x=None, a=None, b=None):
    mu = _num(mu, "mu")
    sigma = _num(sigma, "sigma")
    if sigma <= 0:
        raise ValueError("sigma")
    x, a, b = _num(x, "x"), _num(a, "a"), _num(b, "b")
    if b < a:
        raise ValueError("b")
    z, za, zb = (x - mu) / sigma, (a - mu) / sigma, (b - mu) / sigma
    # en la cola derecha se restan las colas superiores para no perder precisión
    entre = _phi(-za) - _phi(-zb) if za > 0 else _phi(zb) - _phi(za)
    return {"resultado": _phi(z), "menor": _phi(z), "mayor": _phi(-z), "z": z,
            "za": za, "zb": zb, "entre": max(0.0, entre)}


def calcular(mu=None, sigma=None, x=None, a=None, b=None):
    """P(X ≤ x)."""
    return detalle(mu, sigma, x, a, b)["resultado"]
