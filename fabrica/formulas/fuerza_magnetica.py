"""Fuerza magnética sobre una carga (F = |q|·v·B·senθ) y sobre un conductor recto (F = B·|I|·L·senθ).

modo: q (carga) o i (conductor). Se devuelven módulos (el signo de q o de I solo cambia el sentido).
En modo q, si se da la masa y hay componente de la velocidad perpendicular al campo, se calcula además el radio de
la trayectoria r = m·v·senθ/(|q|·B) (circunferencia si θ = 90°, hélice en los demás casos).
Unidades: uq = c, mc, uc, nc, e (carga elemental); uv = ms, kms; ub = t, mt, ut; um = kg, me, mp, u; ul = m, cm.
La misma lógica está en fabrica/calculadoras/fuerza_magnetica/puro.js.
"""
import math

E = 1.602176634e-19  # C (exacto, SI)
CARGA = {"c": 1.0, "mc": 1e-3, "uc": 1e-6, "nc": 1e-9, "e": E}
VEL = {"ms": 1.0, "kms": 1e3}
CAMPO = {"t": 1.0, "mt": 1e-3, "ut": 1e-6}
# CODATA 2022 (NIST): masa del electrón, del protón y constante de masa atómica, en kg
MASA = {"kg": 1.0, "me": 9.1093837139e-31, "mp": 1.67262192595e-27, "u": 1.66053906892e-27}
LON = {"m": 1.0, "cm": 1e-2}
C_LUZ = 299792458.0


def _num(x, campo, factor, minimo, maximo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        n = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(n):
        raise ValueError(campo)
    v = n * factor
    if not minimo <= v <= maximo:
        raise ValueError(campo)
    return v


def _unidad(u, tabla, campo):
    if u not in tabla:
        raise ValueError(campo)
    return tabla[u]


def detalle(modo=None, q=None, v=None, b=None, ang=90, m=None, i=None, l=None,
            uq="uc", uv="ms", ub="t", um="kg", ul="m"):
    if modo not in ("q", "i"):
        raise ValueError("modo")
    B = _num(b, "b", _unidad(ub, CAMPO, "ub"), 0.0, 1e12)
    a = _num(ang, "ang", 1.0, 0.0, 180.0)
    s = 0.0 if a in (0.0, 180.0) else math.sin(a * math.pi / 180.0)
    r = None
    if modo == "q":
        Q = abs(_num(q, "q", _unidad(uq, CARGA, "uq"), -1e12, 1e12))
        V = _num(v, "v", _unidad(uv, VEL, "uv"), 0.0, C_LUZ)
        fmax = Q * V * B
        if m is not None and m != "":
            M = _num(m, "m", _unidad(um, MASA, "um"), 0.0, 1e12)
            if M <= 0:
                raise ValueError("m")
            if Q > 0 and B > 0 and V * s > 0:
                r = M * V * s / (Q * B)
    else:
        I = abs(_num(i, "i", 1.0, -1e12, 1e12))
        L = _num(l, "l", _unidad(ul, LON, "ul"), 0.0, 1e12)
        fmax = B * I * L
    F = fmax * s
    return {"f": F, "fmax": fmax, "sen": s, "r": r, "resultado": F}


def calcular(**entrada):
    """Módulo de la fuerza magnética en newtons."""
    return detalle(**entrada)["resultado"]
