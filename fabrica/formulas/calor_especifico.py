"""Calor intercambiado sin cambio de estado: Q = m · c · ΔT, despejando la magnitud que falte.

modo es la magnitud buscada: q (J), m (kg), c (J/(kg·°C)) o dt (variación de temperatura en °C, negativa si
se enfría). m y c deben ser mayores que 0; q y dt pueden ser negativos o cero. Para hallar m o c, q y dt no
pueden ser 0 y deben tener el mismo signo. Todos los valores, hasta 1e12 en valor absoluto.
La misma lógica está en fabrica/calculadoras/calor_especifico/puro.js.
"""
import math

MODOS = ("q", "m", "c", "dt")


def _num(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or abs(v) > 1e12 or (campo in ("m", "c") and v <= 0):
        raise ValueError(campo)
    return v


def detalle(modo=None, q=None, m=None, c=None, dt=None):
    if modo not in MODOS:
        raise ValueError("modo")
    dados = {"q": q, "m": m, "c": c, "dt": dt}
    x = {k: _num(dados[k], k) for k in MODOS if k != modo}
    if modo == "q":
        x["q"] = x["m"] * x["c"] * x["dt"]
    elif modo == "dt":
        divisor = x["m"] * x["c"]
        if divisor == 0:
            raise ValueError("m")
        x["dt"] = x["q"] / divisor
    else:
        otro = "c" if modo == "m" else "m"
        if x["q"] == 0 or x["dt"] == 0 or (x["q"] > 0) != (x["dt"] > 0):
            raise ValueError("signo")
        divisor = x[otro] * x["dt"]
        if divisor == 0:
            raise ValueError("signo")
        x[modo] = x["q"] / divisor
    if not all(math.isfinite(v) for v in x.values()) or (modo in ("m", "c") and x[modo] == 0):
        raise ValueError("rango")
    x = {k: v + 0.0 for k, v in x.items()}
    x["resultado"] = x[modo]
    x["kj"] = x["q"] / 1000
    return x


def calcular(modo=None, q=None, m=None, c=None, dt=None):
    """La magnitud pedida en modo."""
    return detalle(modo, q, m, c, dt)["resultado"]
