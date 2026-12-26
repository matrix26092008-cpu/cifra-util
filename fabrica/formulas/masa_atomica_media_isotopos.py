"""Masa atómica media de un elemento a partir de sus isótopos: Σ(masa_i · abundancia_i) / Σ abundancia_i."""
from __future__ import annotations

import math


def _num(x, campo):
    if isinstance(x, bool):
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo) from None
    if not math.isfinite(v):
        raise ValueError(campo)
    return v


def detalle(**d):
    suma = producto = 0.0
    filas = 0
    for i in range(1, 5):
        km, ka = f"m{i}", f"a{i}"
        vm, va = d.get(km), d.get(ka)
        if vm in (None, "") and va in (None, ""):
            continue
        masa = _num(vm, km)
        if not 0 < masa <= 400:
            raise ValueError(km)
        ab = _num(va, ka)
        if not 0 <= ab <= 100:
            raise ValueError(ka)
        suma += ab
        producto += masa * ab
        filas += 1
    if filas == 0:
        raise ValueError("m1")
    if abs(suma - 100) > 0.1 + 1e-9:
        raise ValueError("suma")
    media = producto / suma
    return {"resultado": media, "masa_media": media, "suma_abundancias": suma, "n_isotopos": filas}


def calcular(**d):
    return detalle(**d)["resultado"]
