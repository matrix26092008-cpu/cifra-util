"""Distribución de Poisson de parámetro λ (media de sucesos por intervalo).

  P(X = k) = e^(−λ) · λ^k / k!          (NIST/SEMATECH e-Handbook, 1.3.6.6.19)
  P(X <= k) = suma de P(X = i) para i = 0..k
  media = λ; varianza = λ; desviación típica = raíz de λ
0 < λ <= 1000; k entero de 0 a 2000.
La misma lógica está en fabrica/calculadoras/distribucion_poisson/puro.js.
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


def _probabilidades(lam, hasta):
    """Lista P(X = 0..hasta), por logaritmos para no desbordar."""
    lp, lista = -lam, []
    for j in range(hasta + 1):
        if j:
            lp += math.log(lam / j)
        lista.append(math.exp(lp))
    return lista


def detalle(lam=None, k=None):
    lam = _num(lam, "lam")
    if not 0 < lam <= 1000:
        raise ValueError("lam")
    k = _num(k, "k")
    if k != int(k) or not 0 <= k <= 2000:
        raise ValueError("k")
    k = int(k)
    # la cola superior se suma término a término hasta donde ya no aporta
    pr = _probabilidades(lam, max(k, math.ceil(lam)) + math.ceil(40 * math.sqrt(lam)) + 60)
    como_mucho = min(1.0, sum(pr[:k + 1]))
    al_menos = min(1.0, sum(pr[k:]))
    return {"resultado": pr[k], "exacta": pr[k], "como_mucho": como_mucho, "al_menos": al_menos,
            "mas_de": min(1.0, sum(pr[k + 1:])), "media": lam, "varianza": lam, "desviacion": math.sqrt(lam)}


def calcular(lam=None, k=None):
    """P(X = k)."""
    return detalle(lam, k)["resultado"]
