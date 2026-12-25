"""Porcentaje en masa y porcentaje en volumen de una disolución.

modo: masa        % en masa = s / t · 100 (s = masa de soluto, t = masa de disolución, misma unidad)
      volumen     % en volumen = s / t · 100 (volumen de soluto y de disolución)
      disolvente  % en masa a partir de la masa de soluto s y la de disolvente d: s / (s + d) · 100
      soluto_masa masa de soluto = p · t / 100
      soluto_vol  volumen de soluto = p · t / 100
No se suman volúmenes de soluto y disolvente. La misma lógica está en .../porcentaje_masa_disolucion/puro.js.
"""
import math

MODOS = {"masa": ("s", "t"), "volumen": ("s", "t"), "disolvente": ("s", "d"),
         "soluto_masa": ("p", "t"), "soluto_vol": ("p", "t")}


def _num(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or not 0 < v <= 1e12:
        raise ValueError(campo)
    return v


def detalle(modo=None, s=None, d=None, p=None, t=None):
    if modo not in MODOS:
        raise ValueError("modo")
    ent = {"s": s, "d": d, "p": p, "t": t}
    x = {k: _num(ent[k], k) for k in MODOS[modo]}
    if modo in ("masa", "volumen"):
        if x["s"] > x["t"]:
            raise ValueError("s")
        soluto, total = x["s"], x["t"]
        pct = soluto / total * 100
    elif modo == "disolvente":
        soluto, total = x["s"], x["s"] + x["d"]
        pct = soluto / total * 100
    else:
        if x["p"] > 100:
            raise ValueError("p")
        pct, total = x["p"], x["t"]
        soluto = pct * total / 100
    sal = {"resultado": soluto if modo.startswith("soluto") else pct, "pct": pct, "soluto": soluto, "total": total}
    if modo not in ("volumen", "soluto_vol"):
        sal["resto"] = total - soluto
    return sal


def calcular(modo=None, s=None, d=None, p=None, t=None):
    """Porcentaje (masa, volumen, disolvente) o cantidad de soluto (soluto_masa, soluto_vol)."""
    return detalle(modo, s, d, p, t)["resultado"]
