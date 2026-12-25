"""Densidad, masa y volumen: ρ = m / V, calculando la magnitud que falte.

modo indica la magnitud que se calcula: d (densidad), m (masa) o v (volumen). Las otras dos deben ser
números mayores que 0 y hasta 1e12. La magnitud calculada sale en la unidad elegida para ella.
Unidades: um = g, kg, t; uv = cm3, ml, l, m3; ud = g_cm3, kg_m3, kg_l.
La misma lógica está en fabrica/calculadoras/densidad_masa_volumen/puro.js.
"""
import math

MODOS = ("d", "m", "v")
MASA = {"g": 0.001, "kg": 1.0, "t": 1000.0}                       # kg
VOLUMEN = {"cm3": 1e-6, "ml": 1e-6, "l": 0.001, "m3": 1.0}         # m³
DENSIDAD = {"g_cm3": 1000.0, "kg_m3": 1.0, "kg_l": 1000.0}         # kg/m³


def _num(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        n = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(n) or not 0 < n <= 1e12:
        raise ValueError(campo)
    return n


def detalle(modo=None, m=None, v=None, d=None, um="g", uv="cm3", ud="g_cm3"):
    if modo not in MODOS:
        raise ValueError("modo")
    for campo, val, tabla in (("um", um, MASA), ("uv", uv, VOLUMEN), ("ud", ud, DENSIDAD)):
        if val not in tabla:
            raise ValueError(campo)
    if modo == "d":
        M, V = _num(m, "m"), _num(v, "v")
        D = M * MASA[um] / (V * VOLUMEN[uv]) / DENSIDAD[ud]
    elif modo == "m":
        D, V = _num(d, "d"), _num(v, "v")
        M = D * DENSIDAD[ud] * V * VOLUMEN[uv] / MASA[um]
    else:
        M, D = _num(m, "m"), _num(d, "d")
        V = M * MASA[um] / (D * DENSIDAD[ud]) / VOLUMEN[uv]
    kg_m3 = D * DENSIDAD[ud]
    sal = {"m": M, "v": V, "d": D, "kg_m3": kg_m3, "g_cm3": kg_m3 / 1000}
    sal["resultado"] = sal[modo]
    return sal


def calcular(modo=None, m=None, v=None, d=None, um="g", uv="cm3", ud="g_cm3"):
    """La magnitud indicada por modo, en la unidad elegida para ella."""
    return detalle(modo, m, v, d, um, uv, ud)["resultado"]
