"""Rendimiento porcentual de una reacción química: rendimiento = real / teórico · 100, y sus dos despejes.

modo indica la magnitud que se calcula: rend (rendimiento, %), real (cantidad obtenida) o teorico (cantidad teórica).
Las cantidades real y teórica van en la misma unidad (um = mg, g, kg, mol), que solo sirve de rótulo.
La misma lógica está en fabrica/calculadoras/rendimiento_reaccion/puro.js.
"""
import math

MODOS = ("rend", "real", "teorico")
UNIDADES = ("mg", "g", "kg", "mol")
LIMITE = 1e12


def _num(x, campo, minimo_abierto, maximo=LIMITE):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or v < 0 or v > maximo or (minimo_abierto and v == 0):
        raise ValueError(campo)
    return v


def detalle(modo=None, real=None, teorico=None, rend=None, um="g"):
    if modo not in MODOS:
        raise ValueError("modo")
    if um not in UNIDADES:
        raise ValueError("um")
    if modo == "rend":
        real = _num(real, "real", False)
        teorico = _num(teorico, "teorico", True)
        rend = real / teorico * 100
    elif modo == "real":
        teorico = _num(teorico, "teorico", True)
        rend = _num(rend, "rend", False, 100)
        real = teorico * rend / 100
    else:
        real = _num(real, "real", True)
        rend = _num(rend, "rend", True, 100)
        teorico = real * 100 / rend
    s = {"rend": rend, "real": real, "teorico": teorico, "diferencia": teorico - real}
    s["resultado"] = s[modo]
    return s


def calcular(modo=None, real=None, teorico=None, rend=None, um="g"):
    """Rendimiento (%), cantidad real o cantidad teórica, según «modo»."""
    return detalle(modo, real, teorico, rend, um)["resultado"]
