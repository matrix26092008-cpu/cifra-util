"""Lente delgada: posición de la imagen, distancia focal o posición del objeto, con aumento y potencia.

conv es el convenio de signos:
  rp  (real positivo): 1/f = 1/do + 1/di; objeto real do > 0, imagen real di > 0; aumento m = -di/do.
  dc  (cartesiano o DIN): 1/s' - 1/s = 1/f'; el objeto real tiene s < 0; aumento m = s'/s.
modo indica qué se calcula: i (imagen), f (distancia focal) u o (objeto). f > 0 convergente, f < 0 divergente.
Distancias en cm; la potencia va en dioptrías (100 / f en cm). Aumento negativo = imagen invertida.
La misma lógica está en fabrica/calculadoras/lente_delgada/puro.js.
"""
import math


def _num(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or abs(v) > 1e9 or abs(v) < 1e-6:
        raise ValueError(campo)
    return v


def _inverso_resta(a, b, codigo):
    """1 / (1/a - 1/b), con error si la diferencia es nula."""
    d = 1 / a - 1 / b
    if abs(d) <= 1e-12 * (abs(1 / a) + abs(1 / b)):
        raise ValueError(codigo)
    return 1 / d


def detalle(modo=None, conv="rp", f=None, o=None, i=None):
    if modo not in ("i", "f", "o"):
        raise ValueError("modo")
    if conv not in ("rp", "dc"):
        raise ValueError("conv")
    signo = 1 if conv == "rp" else -1  # distancia al objeto (positiva) = signo * o
    foco = do = di = None
    if modo != "f":
        foco = _num(f, "f")
    if modo != "o":
        do = signo * _num(o, "o")
        if do < 0:
            raise ValueError("o")
    if modo != "i":
        di = _num(i, "i")
    if modo == "i":
        di = _inverso_resta(foco, do, "foco")
    elif modo == "f":
        foco = _inverso_resta(do, -di, "infinito")
    else:
        do = _inverso_resta(foco, di, "sin_objeto")
        if do < 0:
            raise ValueError("sin_objeto")
    objeto = signo * do
    res = {"i": di, "f": foco, "o": objeto}[modo]
    return {"resultado": res, "f": foco, "objeto": objeto, "imagen": di, "aumento": -di / do,
            "potencia": 100 / foco, "real": 1 if di > 0 else 0}


def calcular(modo=None, conv="rp", f=None, o=None, i=None):
    """La magnitud que pide modo."""
    return detalle(modo, conv, f, o, i)["resultado"]
