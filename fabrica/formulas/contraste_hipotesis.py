"""Contraste de hipótesis con estadístico z: media con desviación típica conocida o proporción.

  media:      z = (x̄ − μ0) / (σ/√n)                 (NIST e-Handbook 7.2.2)
  proporción: z = (p̂ − p0) / √(p0·(1 − p0)/n)       (NIST e-Handbook 7.2.4), p̂ = éxitos/n
  valor p según la hipótesis alternativa; se rechaza H0 si p <= α.
La misma lógica está en fabrica/calculadoras/contraste_hipotesis/puro.js.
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


def _cola_superior(z):
    """P(Z > z) de la normal estándar."""
    return 0.5 * math.erfc(z / math.sqrt(2))


def _critico(area):
    """z tal que P(Z > z) = area, por bisección."""
    a, b = -40.0, 40.0
    for _ in range(200):
        m = (a + b) / 2
        if _cola_superior(m) > area:
            a = m
        else:
            b = m
    return (a + b) / 2


def detalle(tipo="media", cola="bilateral", media=None, mu0=None, sigma=None,
            exitos=None, p0=None, n=None, alfa=None):
    if tipo not in ("media", "proporcion"):
        raise ValueError("tipo")
    if cola not in ("bilateral", "derecha", "izquierda"):
        raise ValueError("cola")
    ok = 1
    if tipo == "media":
        media = _num(media, "media")
        mu0 = _num(mu0, "mu0")
        sigma = _num(sigma, "sigma")
        if sigma <= 0:
            raise ValueError("sigma")
    else:
        p0 = _num(p0, "p0")
        if not 0 < p0 < 1:
            raise ValueError("p0")
    n = _num(n, "n")
    if n != int(n) or n < 1:
        raise ValueError("n")
    n = int(n)
    if tipo == "proporcion":
        exitos = _num(exitos, "exitos")
        if exitos != int(exitos) or not 0 <= exitos <= n:
            raise ValueError("exitos")
    alfa = _num(alfa, "alfa")
    if not 0.000001 <= alfa <= 0.5:
        raise ValueError("alfa")
    if tipo == "media":
        estimacion, nulo, ee = media, mu0, sigma / math.sqrt(n)
    else:
        estimacion, nulo, ee = exitos / n, p0, math.sqrt(p0 * (1 - p0) / n)
        ok = 1 if n > 30 and min(n * p0, n * (1 - p0)) >= 5 - 1e-9 else 0
    z = (estimacion - nulo) / ee
    if cola == "bilateral":
        p, zc = 2 * _cola_superior(abs(z)), _critico(alfa / 2)
    elif cola == "derecha":
        p, zc = _cola_superior(z), _critico(alfa)
    else:
        p, zc = _cola_superior(-z), -_critico(alfa)
    p = min(1.0, p)
    return {"resultado": z, "z": z, "p_valor": p, "rechaza": 1 if p <= alfa else 0,
            "z_critico": zc, "estimacion": estimacion, "error_estandar": ee,
            "aproximacion_ok": ok}


def calcular(**entrada):
    """Estadístico z."""
    return detalle(**entrada)["resultado"]
