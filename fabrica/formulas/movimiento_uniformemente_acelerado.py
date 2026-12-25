"""Movimiento rectilíneo uniformemente acelerado (y caída libre, con a = g).

  v = v0 + a · t      s = v0 · t + ½ · a · t²      (s es el desplazamiento, con signo)
modo: vs (v y s a partir de v0, a, t), a (aceleración a partir de v0, v, t), t (tiempo a partir de
v0, v, a) o ts (primer instante t >= 0 en que se alcanza el desplazamiento s, y v en ese instante).
La misma lógica está en fabrica/calculadoras/movimiento_uniformemente_acelerado/puro.js.
"""
import math


def _num(x, campo, maximo=1e9, minimo=None):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or abs(v) > maximo or (minimo is not None and v < minimo):
        raise ValueError(campo)
    return v


def detalle(modo=None, v0=None, v=None, a=None, t=None, s=None):
    if modo not in ("vs", "a", "t", "ts"):
        raise ValueError("modo")
    v0 = _num(v0, "v0")
    if modo == "vs":
        a, t = _num(a, "a"), _num(t, "t", minimo=0)
        v = v0 + a * t
        s = v0 * t + 0.5 * a * t * t
        res = v
    elif modo == "a":
        v, t = _num(v, "v"), _num(t, "t", minimo=0)
        if t == 0:
            raise ValueError("t")
        a = (v - v0) / t
        s = v0 * t + 0.5 * a * t * t
        res = a
    elif modo == "t":
        v, a = _num(v, "v"), _num(a, "a")
        if a == 0 or (v - v0) / a < 0:
            raise ValueError("sin_t")
        t = abs((v - v0) / a)
        s = v0 * t + 0.5 * a * t * t
        res = t
    else:
        a, s = _num(a, "a"), _num(s, "s", 1e18)
        t = _primer_t(v0, a, s)
        v = v0 + a * t
        res = t
    return {"resultado": res, "v0": v0, "v": v, "a": a, "t": t, "s": s}


def _primer_t(v0, a, s):
    if s == 0:
        return 0.0
    if a == 0:
        if v0 == 0 or s / v0 < 0:
            raise ValueError("sin_s")
        return s / v0
    disc = v0 * v0 + 2 * a * s
    if disc < -1e-9 * v0 * v0:
        raise ValueError("sin_s")
    r = math.sqrt(max(disc, 0.0))
    # raíces de ½·a·t² + v0·t − s = 0, en la forma que no resta números casi iguales
    q = -(v0 + (r if v0 >= 0 else -r))
    raices = [q / a]
    if q != 0:
        raices.append(-2 * s / q)
    buenas = [x for x in raices if x >= 0]
    if not buenas:
        raise ValueError("sin_s")
    return min(buenas)


def calcular(modo=None, v0=None, v=None, a=None, t=None, s=None):
    """v (modo vs), a (modo a) o t (modos t y ts)."""
    return detalle(modo, v0, v, a, t, s)["resultado"]
