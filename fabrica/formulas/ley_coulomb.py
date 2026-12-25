"""Ley de Coulomb: fuerza entre dos cargas puntuales en el vacío.

  F = k · |q1 · q2| / r²      k = 1 / (4·π·ε0)
ε0 = 8,854 187 8188·10^-12 F/m (permitividad del vacío, CODATA, NIST).
Unidades: cargas en C, mC, uC (microculombios) o nC; distancia en m, cm o mm. La fuerza sale en newtons (módulo);
«signo» vale 1 si las cargas se repelen, -1 si se atraen y 0 si alguna es nula.
La misma lógica está en fabrica/calculadoras/ley_coulomb/puro.js.
"""
import math

EPS0 = 8.8541878188e-12
UQ = {"c": 1.0, "mc": 1e-3, "uc": 1e-6, "nc": 1e-9}
UR = {"m": 1.0, "cm": 1e-2, "mm": 1e-3}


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


def detalle(q1=None, q2=None, r=None, uq1="uc", uq2="uc", ur="m"):
    for u, tabla, campo in ((uq1, UQ, "q1"), (uq2, UQ, "q2"), (ur, UR, "r")):
        if u not in tabla:
            raise ValueError(campo)
    a = _num(q1, "q1") * UQ[uq1]
    b = _num(q2, "q2") * UQ[uq2]
    d = _num(r, "r") * UR[ur]
    if not d >= 1e-15:
        raise ValueError("r")
    k = 1 / (4 * math.pi * EPS0)
    f = k * abs(a * b) / (d * d)
    signo = 0 if a == 0 or b == 0 else (1 if (a > 0) == (b > 0) else -1)
    return {"resultado": f, "signo": signo, "k": k, "q1_c": a, "q2_c": b, "r_m": d}


def calcular(q1=None, q2=None, r=None, uq1="uc", uq2="uc", ur="m"):
    """Módulo de la fuerza en newtons."""
    return detalle(q1, q2, r, uq1, uq2, ur)["resultado"]
