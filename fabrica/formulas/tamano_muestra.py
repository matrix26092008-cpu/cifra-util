"""Tamaño de muestra para estimar una proporción o una media con un margen de error y un nivel de confianza.

  proporción:  n0 = z² · p · (1 − p) / e²        (NIST/SEMATECH e-Handbook, 3.3.3.3)
  media:       n0 = z² · σ² / e²                 (NIST/SEMATECH e-Handbook, 3.3.3.3)
  población finita de N elementos, muestreo sin reposición:
               n = n0 / (1 + (n0 − 1) / N)       (INE, J. Mirás, Elementos de muestreo para poblaciones finitas)
El tamaño se redondea hacia arriba. z es el cuantil 1 − α/2 de la normal tipificada.
p y el margen de la proporción van en %; σ y el margen de la media, en las unidades de la variable.
La misma lógica está en fabrica/calculadoras/tamano_muestra/puro.js.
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
    if not math.isfinite(v) or abs(v) > 1e12:
        raise ValueError(campo)
    return v


def detalle(tipo="proporcion", confianza=95, p=None, ep=None, sigma=None, em=None, N=None):
    if tipo not in ("proporcion", "media"):
        raise ValueError("tipo")
    c = _num(confianza, "confianza")
    if not 50 <= c <= 99.99:
        raise ValueError("confianza")
    z = NormalDist().inv_cdf(0.5 + c / 200)
    if tipo == "proporcion":
        p = _num(p, "p")
        if not 0 < p < 100:
            raise ValueError("p")
        e = _num(ep, "ep")
        if not 0 < e < 100:
            raise ValueError("ep")
        n0 = z * z * (p / 100) * (1 - p / 100) / (e / 100) ** 2
    else:
        s = _num(sigma, "sigma")
        if s <= 0:
            raise ValueError("sigma")
        e = _num(em, "em")
        if e <= 0:
            raise ValueError("em")
        n0 = (z * s / e) ** 2
    if not n0 <= 1e12:
        raise ValueError("ep" if tipo == "proporcion" else "em")
    exacto = n0
    if N is not None and N != "":
        N = _num(N, "N")
        if N != math.floor(N) or N < 1:
            raise ValueError("N")
        exacto = n0 / (1 + (n0 - 1) / N)
    n = max(1, math.ceil(exacto - 1e-9))
    return {"resultado": n, "n": n, "n_infinita": max(1, math.ceil(n0 - 1e-9)), "n0": n0, "exacto": exacto, "z": z}


def calcular(tipo="proporcion", confianza=95, p=None, ep=None, sigma=None, em=None, N=None):
    """Tamaño de muestra, redondeado hacia arriba."""
    return detalle(tipo, confianza, p, ep, sigma, em, N)["resultado"]
