"""Producto de solubilidad de una sal AmBn en agua pura (disolución ideal, sin ion común ni hidrólisis).

Kps = [A]^m · [B]^n = (m·s)^m · (n·s)^n. El número principal es p = -log10 de la magnitud calculada
(ps si se parte de Kps; pKps si se parte de s). Los valores se dan como coeficiente × 10^exponente.
"""
from __future__ import annotations

import math


def _num(x, campo):
    if x is None or x == "" or isinstance(x, bool):
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo) from None
    if not math.isfinite(v):
        raise ValueError(campo)
    return v


def _cientifica(x):
    e = math.floor(math.log10(x))
    c = x / 10.0 ** e
    if c >= 10 - 1e-6:
        e += 1
        c = x / 10.0 ** e
    return c, e


def detalle(**d):
    modo = d.get("modo")
    if modo not in ("kps", "s"):
        raise ValueError("modo")
    enteros = {}
    for k in ("m", "n"):
        v = _num(d.get(k), k)
        if v != math.floor(v) or v < 1 or v > 4:
            raise ValueError(k)
        enteros[k] = int(v)
    m, n = enteros["m"], enteros["n"]
    coef = _num(d.get("coef"), "coef")
    if not 0 < coef < 1000:
        raise ValueError("coef")
    exp = _num(d.get("exponente"), "exponente")
    if exp != math.floor(exp) or exp < -80 or exp > 3:
        raise ValueError("exponente")
    mm = 0.0
    if d.get("masa_molar") not in (None, ""):
        mm = _num(d.get("masa_molar"), "masa_molar")
        if mm < 0 or mm > 10000:
            raise ValueError("masa_molar")
    x = coef * 10.0 ** int(exp)
    if modo == "kps":
        kps = x
        s = (x / (m ** m * n ** n)) ** (1.0 / (m + n))
    else:
        s = x
        kps = (m * x) ** m * (n * x) ** n
    if not (kps > 1e-300 and s > 0 and math.isfinite(kps) and s <= 1000):
        raise ValueError("rango")
    ps, pkps = -math.log10(s), -math.log10(kps)
    cs, es = _cientifica(s)
    ck, ek = _cientifica(kps)
    return {"resultado": ps if modo == "kps" else pkps, "s": s, "kps": kps, "ps": ps, "pkps": pkps,
            "s_coef": cs, "s_exp": es, "kps_coef": ck, "kps_exp": ek,
            "cation": m * s, "anion": n * s, "gramos_litro": s * mm if mm > 0 else None}


def calcular(**d):
    return detalle(**d)["resultado"]
