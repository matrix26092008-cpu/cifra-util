"""Ley de desintegración radiactiva.

  N = N0 · (1/2)^(t / T)      λ = ln 2 / T      t = T · log2(N0 / N)
N0 es la cantidad inicial (núcleos, masa o actividad, en cualquier unidad), T el periodo de semidesintegración y
t el tiempo, en la misma unidad que T. modo «restante» (por defecto): se da t y sale N. modo «tiempo»: se da N
(0 < N <= N0) y sale t. La misma lógica está en fabrica/calculadoras/desintegracion_radiactiva/puro.js.
"""
import math


def _num(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v):
        raise ValueError(campo)
    return v


def detalle(n0=None, semivida=None, t=None, n=None, modo=None):
    modo = modo or "restante"
    if modo not in ("restante", "tiempo"):
        raise ValueError("modo")
    n0 = _num(n0, "n0")
    if not 0 < n0 <= 1e30:
        raise ValueError("n0")
    T = _num(semivida, "semivida")
    if not 0 < T <= 1e18:
        raise ValueError("semivida")
    if modo == "restante":
        t = _num(t, "t")
        if not 0 <= t <= 1e18:
            raise ValueError("t")
        vidas = t / T
        n = n0 * 0.5 ** vidas
    else:
        n = _num(n, "n")
        if not 0 < n <= n0:
            raise ValueError("n")
        vidas = math.log2(n0 / n)
        t = T * vidas
    return {"n": n, "t": t, "des": n0 - n, "pct": n / n0 * 100, "vidas": vidas, "lambda": math.log(2) / T,
            "n0": n0, "semivida": T, "modo": modo}


def calcular(n0=None, semivida=None, t=None, n=None, modo=None):
    """La cantidad restante (modo «restante») o el tiempo transcurrido (modo «tiempo»)."""
    d = detalle(n0, semivida, t, n, modo)
    return d["n"] if d["modo"] == "restante" else d["t"]
