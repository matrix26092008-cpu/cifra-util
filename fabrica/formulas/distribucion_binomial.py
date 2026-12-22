"""Distribución binomial B(n, p): probabilidad de k éxitos en n ensayos independientes.

  P(X = k) = C(n, k) · p^k · (1 − p)^(n − k)
  media = n·p; varianza = n·p·(1 − p); desviación típica = raíz de la varianza
n entero de 1 a 1000, 0 <= p <= 1, k entero de 0 a n.
La misma lógica está en fabrica/calculadoras/distribucion_binomial/puro.js.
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


def _probabilidades(n, p):
    """Lista P(X = 0..n), por logaritmos para no desbordar."""
    if p == 0 or p == 1:
        lista = [0.0] * (n + 1)
        lista[n if p == 1 else 0] = 1.0
        return lista
    lp, lq, c, lista = math.log(p), math.log(1 - p), 0.0, []
    for j in range(n + 1):
        if j:
            c += math.log((n - j + 1) / j)
        lista.append(math.exp(c + j * lp + (n - j) * lq))
    return lista


def detalle(n=None, p=None, k=None):
    n = _num(n, "n")
    if n != int(n) or not 1 <= n <= 1000:
        raise ValueError("n")
    p = _num(p, "p")
    if not 0 <= p <= 1:
        raise ValueError("p")
    k = _num(k, "k")
    if k != int(k) or not 0 <= k <= n:
        raise ValueError("k")
    n, k = int(n), int(k)
    pr = _probabilidades(n, p)
    var = n * p * (1 - p)
    return {"resultado": pr[k], "exacta": pr[k], "como_mucho": min(1.0, sum(pr[:k + 1])),
            "al_menos": min(1.0, sum(pr[k:])), "media": n * p, "varianza": var,
            "desviacion": math.sqrt(var)}


def calcular(n=None, p=None, k=None):
    """P(X = k)."""
    return detalle(n, p, k)["resultado"]
