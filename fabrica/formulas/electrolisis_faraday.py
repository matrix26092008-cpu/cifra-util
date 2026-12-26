"""Electrolisis (leyes de Faraday): masa depositada o formada en un electrodo, m = M·I·t/(z·F).

mm = masa molar (g/mol), z = electrones por partícula, i = intensidad (A), t = tiempo (min).
Se supone rendimiento del 100 %. F = 96485,33212 C/mol (NIST, CODATA 2022).
La misma lógica está en fabrica/calculadoras/electrolisis_faraday/puro.js.
"""
import math

F = 96485.33212


def _num(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or not 1e-9 <= v <= 1e9:
        raise ValueError(campo)
    return v


def detalle(mm=None, z=None, i=None, t=None):
    mm = _num(mm, "mm")
    z = _num(z, "z")
    if z != int(z) or not 1 <= z <= 10:
        raise ValueError("z")
    i, t = _num(i, "i"), _num(t, "t")
    q = i * t * 60
    ne = q / F
    n = ne / z
    m = n * mm
    return {"m": m, "q": q, "ne": ne, "n": n, "resultado": m}


def calcular(mm=None, z=None, i=None, t=None):
    """Masa (g)."""
    return detalle(mm, z, i, t)["resultado"]
