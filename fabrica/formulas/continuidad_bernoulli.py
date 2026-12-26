"""Fluido ideal (incompresible, sin rozamiento, régimen permanente) en una tubería.

  Continuidad: Q = v1·A1 = v2·A2, luego v2 = v1·(d1/d2)²
  Bernoulli:   p2 = p1 + ρ·(v1² − v2²)/2 − ρ·g·dz      (dz = altura de la sección 2 menos la de la 1)
Entradas: d1 y d2 en cm, v1 en m/s, p1 en kPa (absoluta), rho en kg/m³, dz en m, g en m/s².
La misma lógica está en fabrica/calculadoras/continuidad_bernoulli/puro.js.
"""
import math


def _num(x, campo, minimo, maximo, abierto=False):
    if isinstance(x, bool) or x is None or str(x).strip() == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or not minimo <= v <= maximo or (abierto and v == minimo):
        raise ValueError(campo)
    return v


def detalle(d1=None, d2=None, v1=None, p1=None, rho=None, dz=None, g=None):
    d1 = _num(d1, "d1", 0, 1000, True)
    d2 = _num(d2, "d2", 0, 1000, True)
    v1 = _num(v1, "v1", 0, 1000)
    p1 = _num(p1, "p1", 0, 1e6, True)
    rho = _num(rho, "rho", 0, 1e5, True)
    dz = _num(dz, "dz", -1e4, 1e4)
    g = _num(g, "g", 0, 100, True)
    v2 = v1 * (d1 / d2) ** 2
    q_ls = v1 * math.pi * (d1 / 200) ** 2 * 1000
    p2 = p1 + (rho * (v1 * v1 - v2 * v2) / 2 - rho * g * dz) / 1000
    if p2 < 0:
        raise ValueError("p2")
    return {"p2_kpa": p2, "v2": v2, "q_ls": q_ls, "dp_kpa": p2 - p1, "resultado": p2}


def calcular(d1=None, d2=None, v1=None, p1=None, rho=None, dz=None, g=None):
    """Presión en la sección 2, en kPa."""
    return detalle(d1, d2, v1, p1, rho, dz, g)["resultado"]
