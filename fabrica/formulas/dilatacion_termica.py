"""Dilatación térmica lineal, superficial y volumétrica: ΔX = k·X0·ΔT.

modo: lineal (X0 en m, coef = α), superficial (X0 en m², coef = α, se usa 2α) o volumetrica (X0 en m³, coef = γ).
coef en 10⁻⁶ K⁻¹ (lo escribe el usuario; no hay tabla). dt = variación de temperatura en K (igual en °C).
resultado = variación en mm, cm² o L según el modo. La misma lógica está en
fabrica/calculadoras/dilatacion_termica/puro.js.
"""
import math


def _num(x, campo, maximo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or abs(v) > maximo:
        raise ValueError(campo)
    return v


def detalle(modo=None, x0=None, coef=None, dt=None):
    if modo not in ("lineal", "superficial", "volumetrica"):
        raise ValueError("modo")
    x0 = _num(x0, "x0", 1e9)
    if x0 <= 0:
        raise ValueError("x0")
    coef = _num(coef, "coef", 1e5)
    dt = _num(dt, "dt", 1e5)
    k = coef * (2 if modo == "superficial" else 1)
    delta = k * 1e-6 * x0 * dt
    final = x0 + delta
    if final <= 0:
        raise ValueError("rango")
    escala = {"lineal": 1e3, "superficial": 1e4, "volumetrica": 1e3}[modo]
    return {"resultado": delta * escala, "variacion": delta, "final": final, "coef_usado": k,
            "relativa": delta / x0 * 100}


def calcular(modo=None, x0=None, coef=None, dt=None):
    """Variación de longitud (mm), superficie (cm²) o volumen (L)."""
    return detalle(modo, x0, coef, dt)["resultado"]
