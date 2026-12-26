"""Valoración ácido-base: concentración desconocida en el punto de equivalencia.

Para una reacción ajustada con «na» moles de ácido y «nb» moles de base: n(ácido)/na = n(base)/nb.
modo: acido (se busca la concentración del ácido; la disolución valorante es la base) o base (al revés).
ct = concentración de la disolución valorante (mol/L), vt = volumen gastado hasta la equivalencia (mL),
vx = volumen de la muestra (mL). La misma lógica está en fabrica/calculadoras/valoracion_acido_base/puro.js.
"""
import math

MODOS = ("acido", "base")


def _num(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or not 1e-12 <= v <= 1e12:
        raise ValueError(campo)
    return v


def _coef(x, campo):
    v = _num(x, campo)
    if v != int(v) or not 1 <= v <= 10:
        raise ValueError(campo)
    return int(v)


def detalle(modo=None, ct=None, vt=None, vx=None, na=1, nb=1):
    if modo not in MODOS:
        raise ValueError("modo")
    ct, vt, vx = _num(ct, "ct"), _num(vt, "vt"), _num(vx, "vx")
    na, nb = _coef(na, "na"), _coef(nb, "nb")
    nx, nt = (na, nb) if modo == "acido" else (nb, na)
    mmol_t = ct * vt
    mmol_x = mmol_t * nx / nt
    cx = mmol_x / vx
    return {"cx": cx, "mmol_t": mmol_t, "mmol_x": mmol_x, "nx": nx, "nt": nt, "resultado": cx}


def calcular(modo=None, ct=None, vt=None, vx=None, na=1, nb=1):
    """Concentración desconocida (mol/L)."""
    return detalle(modo, ct, vt, vx, na, nb)["resultado"]
