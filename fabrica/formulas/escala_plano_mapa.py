"""Escalas de planos, mapas y maquetas (escala 1:N).

  modo «real»    medida real   = plano · N / f
  modo «plano»   medida plano  = real · f / N
  modo «escala»  N             = real · f / plano
f = unidades del plano que caben en una unidad real: sistema métrico (plano en cm, real en m) f = 100;
sistema anglosajón (plano en pulgadas, real en pies) f = 12 (NIST Handbook 44, apéndice C: 1 foot = 12 inches).
La misma lógica está en fabrica/calculadoras/escala_plano_mapa/puro.js.
"""
import math

_F = {"metrico": 100, "imperial": 12}
_MODOS = ("real", "plano", "escala")


def _pos(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or v <= 0 or v > 1e9:
        raise ValueError(campo)
    return v


def detalle(modo, sistema="metrico", plano=None, escala=None, real=None):
    if modo not in _MODOS:
        raise ValueError("modo")
    if sistema not in _F:
        raise ValueError("sistema")
    f = _F[sistema]
    if modo == "real":
        plano, escala = _pos(plano, "plano"), _pos(escala, "escala")
        real = plano * escala / f
        r = real
    elif modo == "plano":
        real, escala = _pos(real, "real"), _pos(escala, "escala")
        plano = real * f / escala
        r = plano
    else:
        plano, real = _pos(plano, "plano"), _pos(real, "real")
        escala = real * f / plano
        r = escala
    return {"resultado": r, "plano": plano, "escala": escala, "real": real}


def calcular(modo, sistema="metrico", plano=None, escala=None, real=None):
    """La magnitud que se busca según el modo."""
    return detalle(modo, sistema, plano, escala, real)["resultado"]
