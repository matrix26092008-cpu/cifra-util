"""Ecuación de estado del gas ideal, p·V = n·R·T, despejando la magnitud que falte.

  p en kPa, V en L, n en mol, T en K (con kPa y L el producto p·V sale en julios).
  R = 8,314462618 J/(mol·K) y N_A = 6,02214076e23 1/mol (SI). N = n·N_A.
modo es la incógnita: p, v, n o t. Las otras tres deben ser mayores que 0 y hasta 1e9.
La misma lógica está en fabrica/calculadoras/ley_gases_ideales/puro.js.
"""
import math

R = 8.314462618
NA = 6.02214076e23
MODOS = ("p", "v", "n", "t")


def _num(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or not 0 < v <= 1e9:
        raise ValueError(campo)
    return v


def detalle(modo=None, p=None, v=None, n=None, t=None):
    if modo not in MODOS:
        raise ValueError("modo")
    dados = {"p": p, "v": v, "n": n, "t": t}
    x = {k: _num(dados[k], k) for k in MODOS if k != modo}
    if modo == "p":
        x["p"] = x["n"] * R * x["t"] / x["v"]
    elif modo == "v":
        x["v"] = x["n"] * R * x["t"] / x["p"]
    elif modo == "n":
        x["n"] = x["p"] * x["v"] / (R * x["t"])
    else:
        x["t"] = x["p"] * x["v"] / (x["n"] * R)
    x["tc"] = x["t"] - 273.15
    x["moleculas"] = x["n"] * NA
    x["resultado"] = x[modo]
    return x


def calcular(modo=None, p=None, v=None, n=None, t=None):
    """La magnitud desconocida (kPa, L, mol o K)."""
    return detalle(modo, p, v, n, t)["resultado"]
