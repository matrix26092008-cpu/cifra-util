"""Generador real con resistencia interna: V = ε − I·r.

modo "rext" (datos ε, r y la resistencia exterior R): I = ε / (R + r).
modo "i" (datos ε, r e I): V = ε − I·r.
modo "dos" (dos medidas i1, v1 e i2, v2): r = (v1 − v2)/(i2 − i1), ε = v1 + i1·r.
Potencias (modos rext e i): generada ε·I, perdida I²·r y entregada V·I. En "dos" no se calculan (None).
La misma lógica está en fabrica/calculadoras/generador_resistencia_interna/puro.js.
"""
import math

MODOS = ("rext", "i", "dos")
TOPE = 1e9


def _num(x, campo, cero=True):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or v < 0 or v > TOPE or (v == 0 and not cero):
        raise ValueError(campo)
    return v


def detalle(modo=None, fem=None, r=None, rext=None, i=None, i1=None, v1=None, i2=None, v2=None):
    if modo not in MODOS:
        raise ValueError("modo")
    if modo == "dos":
        a, va = _num(i1, "i1"), _num(v1, "v1")
        b, vb = _num(i2, "i2"), _num(v2, "v2")
        if a == b:
            raise ValueError("i2")
        ri = (va - vb) / (b - a)
        if ri < 0:
            raise ValueError("v2")
        e = va + a * ri
        if e <= 0:
            raise ValueError("v1")
        return {"fem": e, "r_int": ri, "i": None, "v": None, "r_ext": None, "p_gen": None,
                "p_int": None, "p_ext": None, "i_cc": e / ri if ri > 0 else None, "resultado": ri}
    e = _num(fem, "fem", False)
    ri = _num(r, "r")
    if modo == "rext":
        R = _num(rext, "rext")
        if R + ri == 0:
            raise ValueError("rext")
        I = e / (R + ri)
        V = I * R
    else:
        I = _num(i, "i")
        V = e - I * ri
        if V < -1e-9 * e:
            raise ValueError("i")
        V = max(V, 0.0)
        R = V / I if I > 0 else None
    return {"fem": e, "r_int": ri, "i": I, "v": V, "r_ext": R, "p_gen": e * I, "p_int": I * I * ri,
            "p_ext": V * I, "i_cc": e / ri if ri > 0 else None, "resultado": I if modo == "rext" else V}


def calcular(**entrada):
    """I en A (rext), V en V (i) o r en Ω (dos)."""
    return detalle(**entrada)["resultado"]
