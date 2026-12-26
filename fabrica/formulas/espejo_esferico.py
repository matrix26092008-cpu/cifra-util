"""Espejo esférico (aproximación paraxial): posición de la imagen, distancia focal u objeto, con aumento y radio.

conv es el convenio de signos:
  dc  (cartesiano o DIN): 1/s' + 1/s = 1/f; objeto real s < 0; cóncavo f < 0; imagen real s' < 0; A = -s'/s.
  rp  (real positivo): 1/f = 1/do + 1/di; objeto real do > 0; cóncavo f > 0; imagen real di > 0; m = -di/do.
modo indica qué se calcula: i (imagen), f (distancia focal) u o (objeto). Distancias en cm. radio = 2 f.
Aumento negativo = imagen invertida. La misma lógica está en fabrica/calculadoras/espejo_esferico/puro.js.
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


def detalle(modo=None, conv="dc", f=None, o=None, i=None):
    if modo not in ("i", "f", "o"):
        raise ValueError("modo")
    if conv not in ("rp", "dc"):
        raise ValueError("conv")
    s = 1 if conv == "rp" else -1  # valor del convenio = s * valor «real positivo»
    foco = do = di = None
    if modo != "f":
        foco = s * _num(f, "f")
    if modo != "o":
        do = s * _num(o, "o")
        if do < 0:
            raise ValueError("o")
    if modo != "i":
        di = s * _num(i, "i")
    if modo == "i":
        di = _inverso_resta(foco, do, "foco")
    elif modo == "f":
        foco = _inverso_resta(do, -di, "infinito")
    else:
        do = _inverso_resta(foco, di, "sin_objeto")
        if do < 0:
            raise ValueError("sin_objeto")
    res = {"i": s * di, "f": s * foco, "o": s * do}[modo]
    return {"resultado": res, "f": s * foco, "objeto": s * do, "imagen": s * di, "aumento": -di / do,
            "radio": 2 * s * foco, "concavo": 1 if foco > 0 else 0, "real": 1 if di > 0 else 0}


def calcular(modo=None, conv="dc", f=None, o=None, i=None):
    """La magnitud que pide modo."""
    return detalle(modo, conv, f, o, i)["resultado"]
