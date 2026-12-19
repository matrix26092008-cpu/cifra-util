"""Prestación contributiva por desempleo (paro), cuantía mensual (meses de 30 días como el SEPE).
Art. 270 LGSS (BOE-A-2015-11724, apdo. 2 en redacción de la Ley 31/2022): 70 % de la base reguladora los 180 primeros
días y 60 % desde el 181; mínimo 80 % (sin hijos) o 107 % (con hijos a cargo) y máximo 175 % / 200 % (1 hijo) / 225 %
(2 o más) del IPREM mensual incrementado en 1/6; a tiempo parcial los topes se calculan en proporción a las horas.
IPREM 2026: 600 €/mes (DA 90.ª Ley 31/2022, prorrogada; SEPE «Cuantías anuales» 2026). Es la cifra bruta."""
from __future__ import annotations

import math

IPREM_MENSUAL = 600.0


def _r2(x):
    """Redondeo a céntimos, mitad hacia arriba (igual que Math.round en puro.js)."""
    return math.floor(x * 100 + 0.5) / 100


def _num(v, nombre, lo, hi):
    try:
        f = float(v)
    except (TypeError, ValueError):
        raise ValueError(nombre)
    if f != f or f < lo or f > hi:
        raise ValueError(nombre)
    return f


def detalle(base_reguladora_diaria, hijos=0, jornada_pct=100) -> dict:
    br = _num(base_reguladora_diaria, "base_reguladora_diaria", 0.01, 500)
    h = _num(hijos, "hijos", 0, 20)
    if h != int(h):
        raise ValueError("hijos")
    j = _num(jornada_pct, "jornada_pct", 1, 100) / 100
    ip = IPREM_MENSUAL * 7 / 6 * j
    tmin = ip * (1.07 if h >= 1 else 0.80)
    tmax = ip * (1.75 if h == 0 else 2.00 if h == 1 else 2.25)
    mensual = br * 30
    r = {}
    for k, p in (("primeros_180", 0.70), ("desde_181", 0.60)):
        bruto = mensual * p
        r[k] = _r2(min(max(bruto, tmin), tmax))
        r[k + "_tope"] = "minimo" if bruto < tmin else "maximo" if bruto > tmax else ""
    r.update({"base_reguladora_mensual": _r2(mensual), "tope_minimo": _r2(tmin), "tope_maximo": _r2(tmax)})
    return r


def calcular(**e) -> float:
    return detalle(**e)["primeros_180"]
