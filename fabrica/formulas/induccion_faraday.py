"""Flujo magnético y fuerza electromotriz inducida media en una bobina (ley de Faraday).

  Φ = B·A·cos θ (θ: ángulo entre B y la normal a la espira)      ε = −N·(Φ2 − Φ1)/Δt
Modos: «b» cambia el campo (B1→B2, área fija); «a» cambia el área (A1→A2, campo fijo); «f» se dan Φ1 y Φ2.
B en T o mT; área en m2 o cm2; flujo en Wb o mWb; tiempo en s o ms. El resultado es ε en voltios, con signo.
La misma lógica está en fabrica/calculadoras/induccion_faraday/puro.js.
"""
import math

UB = {"t": 1.0, "mt": 1e-3}
UA = {"m2": 1.0, "cm2": 1e-4}
UF = {"wb": 1.0, "mwb": 1e-3}
UT = {"s": 1.0, "ms": 1e-3}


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


def _con(x, unidad, tabla, campo):
    if unidad not in tabla:
        raise ValueError(campo)
    return _num(x, campo) * tabla[unidad]


def _area(x, unidad, campo):
    v = _con(x, unidad, UA, campo)
    if v < 0:
        raise ValueError(campo)
    return v


def detalle(modo="b", n=None, dt=None, b=None, b1=None, b2=None, a=None, a1=None, a2=None, f1=None, f2=None,
            ang=0, ubf="t", ub1="t", ub2="t", uaf="cm2", ua1="cm2", ua2="cm2", uf1="mwb", uf2="mwb", udt="s"):
    if modo not in ("b", "a", "f"):
        raise ValueError("modo")
    vueltas = _num(n, "n")
    if vueltas < 1 or vueltas != int(vueltas):
        raise ValueError("n")
    t = _con(dt, udt, UT, "dt")
    if not t >= 1e-12:
        raise ValueError("dt")
    if modo == "f":
        p1 = _con(f1, uf1, UF, "f1")
        p2 = _con(f2, uf2, UF, "f2")
    else:
        g = _num(ang, "ang")
        if not 0 <= g <= 180:
            raise ValueError("ang")
        c = math.cos(math.radians(g))
        if abs(c) < 1e-12:
            c = 0.0
        if modo == "b":
            x1 = _con(b1, ub1, UB, "b1")
            x2 = _con(b2, ub2, UB, "b2")
            s = _area(a, uaf, "a")
            p1, p2 = x1 * s * c, x2 * s * c
        else:
            x = _con(b, ubf, UB, "b")
            s1 = _area(a1, ua1, "a1")
            s2 = _area(a2, ua2, "a2")
            p1, p2 = x * s1 * c, x * s2 * c
    d = p2 - p1
    fem = -vueltas * d / t
    return {"resultado": fem + 0.0, "modulo_fem": abs(fem), "phi1": p1 + 0.0, "phi2": p2 + 0.0,
            "dphi": d + 0.0, "ndphi": vueltas * d + 0.0, "dt_s": t}


def calcular(**entrada):
    """Fuerza electromotriz inducida media en voltios."""
    return detalle(**entrada)["resultado"]
