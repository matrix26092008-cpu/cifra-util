"""Concentración de una disolución (mol/L y g/L) y dilución C1·V1 = C2·V2.

modo: c  concentración a partir de masa de soluto m (g), masa molar M (g/mol) y volumen de disolución v
      m  masa de soluto para preparar el volumen v con concentración c (mol/L)
      dc concentración final c2 = c1·v1/v2 (v2 >= v1)
      dv volumen de disolución concentrada v1 = c2·v2/c1 (c2 <= c1)
uv = ml o l (unidad de todos los volúmenes). La misma lógica está en .../concentracion_disolucion/puro.js.
"""
import math

MODOS = ("c", "m", "dc", "dv")
VOLUMEN = {"ml": 0.001, "l": 1.0}   # L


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


def detalle(modo=None, m=None, M=None, v=None, c=None, c1=None, v1=None, c2=None, v2=None, uv="ml"):
    if modo not in MODOS:
        raise ValueError("modo")
    if uv not in VOLUMEN:
        raise ValueError("uv")
    if modo == "c":
        masa, mm, vol = _num(m, "m"), _num(M, "M"), _num(v, "v")
        litros = vol * VOLUMEN[uv]
        n = masa / mm
        sal = {"mol_L": n / litros, "g_L": masa / litros, "n": n, "m": masa}
        sal["resultado"] = sal["mol_L"]
    elif modo == "m":
        conc, mm, vol = _num(c, "c"), _num(M, "M"), _num(v, "v")
        n = conc * vol * VOLUMEN[uv]
        sal = {"mol_L": conc, "g_L": conc * mm, "n": n, "m": n * mm}
        sal["resultado"] = sal["m"]
    elif modo == "dc":
        a, b, d = _num(c1, "c1"), _num(v1, "v1"), _num(v2, "v2")
        if d < b:
            raise ValueError("v2")
        sal = {"c2": a * b / d, "v1": b, "n": a * b * VOLUMEN[uv], "factor": d / b}
        sal["resultado"] = sal["c2"]
    else:
        a, b, d = _num(c1, "c1"), _num(c2, "c2"), _num(v2, "v2")
        if b > a:
            raise ValueError("c2")
        sal = {"c2": b, "v1": b * d / a, "n": b * d * VOLUMEN[uv], "factor": a / b}
        sal["resultado"] = sal["v1"]
    return sal


def calcular(modo=None, m=None, M=None, v=None, c=None, c1=None, v1=None, c2=None, v2=None, uv="ml"):
    """mol/L (c), masa en g (m), mol/L finales (dc) o volumen en uv (dv)."""
    return detalle(modo, m, M, v, c, c1, v1, c2, v2, uv)["resultado"]
