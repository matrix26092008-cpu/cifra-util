"""Reactivo limitante, reactivo sobrante y masa de producto de una reacción a·A + b·B → p·P.

Para cada reactivo: moles = masa / masa molar; avance = moles / coeficiente. El menor avance señala el limitante.
masa de producto = avance · p · Mp; sobrante = masa inicial − avance · coeficiente · masa molar.
limitante: 1 = A, 2 = B, 0 = los dos a la vez (proporción estequiométrica).
La misma lógica está en fabrica/calculadoras/reactivo_limitante/puro.js.
"""
import math


def _num(x, campo):
    if isinstance(x, bool):
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or v <= 0 or v > 1e9:
        raise ValueError(campo)
    return v


def detalle(ca=None, cb=None, cp=None, ga=None, gb=None, Ma=None, Mb=None, Mp=None):
    ca, cb, cp = _num(ca, "coef"), _num(cb, "coef"), _num(cp, "coef")
    ga, gb = _num(ga, "masa"), _num(gb, "masa")
    Ma, Mb, Mp = _num(Ma, "molar"), _num(Mb, "molar"), _num(Mp, "molar")
    na, nb = ga / Ma, gb / Mb
    xa, xb = na / ca, nb / cb
    xi = min(xa, xb)
    lim = 0 if abs(xa - xb) <= 1e-9 * max(xa, xb) else (1 if xa < xb else 2)
    usa_a = ga if lim in (0, 1) else xi * ca * Ma
    usa_b = gb if lim in (0, 2) else xi * cb * Mb
    prod = xi * cp * Mp
    return {"resultado": prod, "producto": prod, "moles_producto": xi * cp, "limitante": lim, "avance": xi,
            "moles_a": na, "moles_b": nb, "usa_a": usa_a, "usa_b": usa_b,
            "sobra_a": ga - usa_a, "sobra_b": gb - usa_b, "sobra": (ga - usa_a) + (gb - usa_b)}


def calcular(ca=None, cb=None, cp=None, ga=None, gb=None, Ma=None, Mb=None, Mp=None):
    """Masa de producto, en gramos."""
    return detalle(ca, cb, cp, ga, gb, Ma, Mb, Mp)["resultado"]
