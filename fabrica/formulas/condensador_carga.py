"""Condensador: capacidad, carga, tensión y energía almacenada; asociación en serie y en paralelo.

  C = Q / V      E = ½ · Q · V = ½ · C · V²
  paralelo: Ceq = ΣCi      serie: 1/Ceq = Σ 1/Ci
modo "cv" (dados C y V), "qv" (Q y V), "qc" (Q y C), "serie" o "paralelo" (n = 2 a 4 condensadores c1…c4 y V).
uc es la unidad de las capacidades (f, mf, uf, nf, pf) y uq la de la carga (c, mc, uc, nc, pc).
Salidas en unidades fijas: c_uf (µF), q_uc (µC), v (V), e_mj (mJ).
La misma lógica está en fabrica/calculadoras/condensador_carga/puro.js.
"""
import math

MODOS = ("cv", "qv", "qc", "serie", "paralelo")
UC = {"f": 1.0, "mf": 1e-3, "uf": 1e-6, "nf": 1e-9, "pf": 1e-12}
UQ = {"c": 1.0, "mc": 1e-3, "uc": 1e-6, "nc": 1e-9, "pc": 1e-12}


def _num(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or not 0 < v <= 1e9:
        raise ValueError(campo)
    return v


def detalle(modo=None, c=None, q=None, v=None, n=None, c1=None, c2=None, c3=None, c4=None, uc="uf", uq="uc"):
    if modo not in MODOS:
        raise ValueError("modo")
    if uc not in UC:
        raise ValueError("uc")
    if uq not in UQ:
        raise ValueError("uq")
    extra = {}
    if modo == "cv":
        C = _num(c, "c") * UC[uc]
        V = _num(v, "v")
        Q = C * V
    elif modo == "qv":
        Q = _num(q, "q") * UQ[uq]
        V = _num(v, "v")
        C = Q / V
    elif modo == "qc":
        Q = _num(q, "q") * UQ[uq]
        C = _num(c, "c") * UC[uc]
        V = Q / C
    else:
        if str(n) not in ("2", "3", "4"):
            raise ValueError("n")
        lista = [c1, c2, c3, c4][: int(n)]
        cs = [_num(x, "c%d" % (i + 1)) * UC[uc] for i, x in enumerate(lista)]
        V = _num(v, "v")
        C = sum(cs) if modo == "paralelo" else 1.0 / sum(1.0 / x for x in cs)
        Q = C * V
        for i, x in enumerate(cs):
            if modo == "serie":
                extra["u%d" % (i + 1)] = Q / x
            else:
                extra["q%d_uc" % (i + 1)] = x * V * 1e6
    sal = {"c_uf": C * 1e6, "q_uc": Q * 1e6, "v": V, "e_mj": 0.5 * Q * V * 1e3}
    sal.update(extra)
    sal["resultado"] = sal[{"cv": "q_uc", "qv": "c_uf", "qc": "v"}.get(modo, "c_uf")]
    return sal


def calcular(**entrada):
    """Q en µC (cv), C en µF (qv), V (qc) o capacidad equivalente en µF (serie y paralelo)."""
    return detalle(**entrada)["resultado"]
