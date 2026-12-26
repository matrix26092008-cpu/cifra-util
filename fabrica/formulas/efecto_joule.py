"""Efecto Joule en una resistencia óhmica recorrida por corriente continua.

  modo "ri": P = I²·R      modo "rv": P = V²/R      Q = P·t
Entradas: r en Ω, i en A o v en V, t en s. La misma lógica está en fabrica/calculadoras/efecto_joule/puro.js.
"""
import math


def _num(x, campo, maximo=1e9, cero=True):
    if isinstance(x, bool) or x is None or str(x).strip() == "":
        raise ValueError(campo)
    try:
        n = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(n) or not 0 <= n <= maximo or (n == 0 and not cero):
        raise ValueError(campo)
    return n


def detalle(modo=None, r=None, i=None, v=None, t=None):
    if modo not in ("ri", "rv"):
        raise ValueError("modo")
    r = _num(r, "r", cero=False)
    if modo == "ri":
        i = _num(i, "i")
        v = i * r
    else:
        v = _num(v, "v")
        i = v / r
    t = _num(t, "t")
    p = v * i
    q = p * t
    return {"p_w": p, "q_j": q, "q_kj": q / 1000, "q_kwh": q / 3.6e6, "i_a": i, "v_v": v, "resultado": q}


def calcular(modo=None, r=None, i=None, v=None, t=None):
    """Calor disipado, en julios."""
    return detalle(modo, r, i, v, t)["resultado"]
