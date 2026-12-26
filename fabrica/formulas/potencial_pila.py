"""Potencial estándar de una pila: E° = E°(cátodo) − E°(ánodo), con los dos potenciales de reducción.

ec = potencial estándar de reducción del cátodo (V), ea = el del ánodo (V). Los escribe el usuario.
signo: 1 si E° > 0 (espontánea en condiciones estándar), 0 si E° = 0, -1 si E° < 0.
La misma lógica está en fabrica/calculadoras/potencial_pila/puro.js.
"""
import math


def _num(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or not -10 <= v <= 10:
        raise ValueError(campo)
    return v


def detalle(ec=None, ea=None):
    ec, ea = _num(ec, "ec"), _num(ea, "ea")
    e = ec - ea
    if abs(e) < 1e-9:
        e = 0.0
    signo = 1 if e > 0 else (-1 if e < 0 else 0)
    return {"e": e, "signo": signo, "resultado": e}


def calcular(ec=None, ea=None):
    """E° de la pila (V)."""
    return detalle(ec, ea)["resultado"]
