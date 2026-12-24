"""Ley de Ohm y potencia eléctrica en corriente continua: con dos magnitudes se calculan las otras dos.

  V = I · R      P = V · I      (de ambas: P = I² · R = V² / R)
modo indica las dos magnitudes conocidas: vi, vr, ir, vp, ip o rp. Deben ser números mayores que 0 y hasta 1e9.
La misma lógica está en fabrica/calculadoras/ley_ohm/puro.js.
"""
import math

MODOS = ("vi", "vr", "ir", "vp", "ip", "rp")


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


def detalle(modo=None, v=None, i=None, r=None, p=None):
    if modo not in MODOS:
        raise ValueError("modo")
    dados = {"v": v, "i": i, "r": r, "p": p}
    x = {k: _num(dados[k], k) for k in modo}
    if modo == "vi":
        V, I = x["v"], x["i"]
        R, P = V / I, V * I
    elif modo == "vr":
        V, R = x["v"], x["r"]
        I = V / R
        P = V * I
    elif modo == "ir":
        I, R = x["i"], x["r"]
        V = I * R
        P = V * I
    elif modo == "vp":
        V, P = x["v"], x["p"]
        I = P / V
        R = V / I
    elif modo == "ip":
        I, P = x["i"], x["p"]
        V = P / I
        R = V / I
    else:
        R, P = x["r"], x["p"]
        I = math.sqrt(P / R)
        V = I * R
    sal = {"v": V, "i": I, "r": R, "p": P}
    sal["resultado"] = next(sal[k] for k in "virp" if k not in modo)
    return sal


def calcular(modo=None, v=None, i=None, r=None, p=None):
    """La primera de las dos magnitudes calculadas, en el orden V, I, R, P."""
    return detalle(modo, v, i, r, p)["resultado"]
