"""Rendimiento (eficiencia) de una transformación de energía.

  r = E_útil / E_total · 100 (%)      E_disipada = E_total − E_útil
modo «rendimiento» (por defecto): total > 0 y 0 <= util <= total. modo «util»: total > 0 y 0 <= r <= 100.
modo «total»: util > 0 y 0 < r <= 100. Las energías van en la misma unidad. La misma lógica está en
fabrica/calculadoras/rendimiento_energetico/puro.js.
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


def detalle(total=None, util=None, r=None, modo=None):
    modo = modo or "rendimiento"
    if modo not in ("rendimiento", "util", "total"):
        raise ValueError("modo")
    if modo == "rendimiento":
        total = _num(total, "total")
        if not 0 < total <= 1e18:
            raise ValueError("total")
        util = _num(util, "util")
        if not 0 <= util <= total:
            raise ValueError("util")
        r = util / total * 100
    elif modo == "util":
        total = _num(total, "total")
        if not 0 < total <= 1e18:
            raise ValueError("total")
        r = _num(r, "r")
        if not 0 <= r <= 100:
            raise ValueError("r")
        util = total * r / 100
    else:
        util = _num(util, "util")
        if not 0 < util <= 1e18:
            raise ValueError("util")
        r = _num(r, "r")
        if not 0 < r <= 100:
            raise ValueError("r")
        total = util * 100 / r
        if total > 1e18:
            raise ValueError("r")
    return {"r": r, "util": util, "total": total, "perdida": total - util, "modo": modo}


def calcular(total=None, util=None, r=None, modo=None):
    """El rendimiento en % o, según el modo, la energía útil o la total."""
    d = detalle(total, util, r, modo)
    return d[{"rendimiento": "r", "util": "util", "total": "total"}[d["modo"]]]
