"""Intervalo de confianza para una media (σ conocida) y para una proporción.

  media:      x̄ ± z·σ/√n                       (NIST/SEMATECH e-Handbook, 7.1.4)
  proporción, «wald»:   p̂ ± z·√(p̂(1−p̂)/n)     (NIST/SEMATECH e-Handbook, 7.2.4.1)
  proporción, «wilson»: las dos soluciones p de |p̂ − p| = z·√(p(1−p)/n)  (NIST 7.2.4.1)
z es el cuantil 1 − α/2 de la normal tipificada; confianza en % entre 50 y 99,99.
La misma lógica está en fabrica/calculadoras/intervalo_confianza/puro.js.
"""
import math
from statistics import NormalDist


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


def _entero(x, campo, minimo):
    v = _num(x, campo)
    if v != math.floor(v) or v < minimo:
        raise ValueError(campo)
    return int(v)


def detalle(tipo="media", media=None, sigma=None, n=None, exitos=None, confianza=95, metodo="wald"):
    if tipo not in ("media", "proporcion"):
        raise ValueError("tipo")
    c = _num(confianza, "confianza")
    if not 50 <= c <= 99.99:
        raise ValueError("confianza")
    z = NormalDist().inv_cdf(0.5 + c / 200)
    n = _entero(n, "n", 1)
    if tipo == "media":
        m = _num(media, "media")
        s = _num(sigma, "sigma")
        if s <= 0:
            raise ValueError("sigma")
        ee = s / math.sqrt(n)
        est, centro, margen = m, m, z * ee
    else:
        if metodo not in ("wald", "wilson"):
            raise ValueError("metodo")
        k = _entero(exitos, "exitos", 0)
        if k > n:
            raise ValueError("exitos")
        p = k / n
        est = p
        ee = math.sqrt(p * (1 - p) / n)
        if metodo == "wald":
            centro, margen = p, z * ee
        else:
            den = 1 + z * z / n
            centro = (p + z * z / (2 * n)) / den
            margen = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return {"resultado": margen, "margen": margen, "inferior": centro - margen, "superior": centro + margen,
            "estimacion": est, "z": z, "error_estandar": ee}


def calcular(tipo="media", media=None, sigma=None, n=None, exitos=None, confianza=95, metodo="wald"):
    """Semiamplitud del intervalo (margen de error)."""
    return detalle(tipo, media, sigma, n, exitos, confianza, metodo)["resultado"]
