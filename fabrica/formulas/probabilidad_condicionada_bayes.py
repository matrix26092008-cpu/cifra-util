"""Probabilidad condicionada, probabilidad total y teorema de Bayes con dos sucesos A y B.

  P(B)     = P(B|A)·P(A) + P(B|no A)·(1 − P(A))
  P(A|B)   = P(B|A)·P(A) / P(B)                     (necesita P(B) > 0)
  P(A|no B) = (1 − P(B|A))·P(A) / (1 − P(B))        (no existe si P(B) = 1: se devuelve None)
La misma lógica está en fabrica/calculadoras/probabilidad_condicionada_bayes/puro.js.
"""
import math


def _prob(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or v < 0 or v > 1:
        raise ValueError(campo)
    return v


def detalle(pa=None, pba=None, pbna=None):
    pa, pba, pbna = _prob(pa, "pa"), _prob(pba, "pba"), _prob(pbna, "pbna")
    pna = 1 - pa
    ab, anb = pa * pba, pa * (1 - pba)
    nab, nanb = pna * pbna, pna * (1 - pbna)
    pb, pnb = ab + nab, anb + nanb
    if pb <= 0:
        raise ValueError("pb0")
    return {"resultado": ab / pb, "p_b": pb, "p_no_b": pnb, "p_a_y_b": ab, "p_a_y_no_b": anb,
            "p_no_a_y_b": nab, "p_no_a_y_no_b": nanb, "p_no_a_dado_b": nab / pb,
            "p_a_dado_no_b": anb / pnb if pnb > 0 else None}


def calcular(pa=None, pba=None, pbna=None):
    """P(A|B) por el teorema de Bayes."""
    return detalle(pa, pba, pbna)["resultado"]
