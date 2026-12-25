"""Teorema de Tales y semejanza: lado desconocido y razones de longitudes, áreas y volúmenes.

a y a2 son lados correspondientes de dos figuras semejantes; b es otro lado de la primera:
k = a2/a, b2 = k·b, razón de áreas k², razón de volúmenes k³. Fuentes por país en fabrica/formulas_calculadoras.json.
"""
import math

_MIN, _MAX = 1e-6, 1e9


def _num(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not (math.isfinite(v) and _MIN <= v <= _MAX):
        raise ValueError(campo)
    return v


def detalle(a, a2, b):
    a, a2, b = _num(a, "a"), _num(a2, "a2"), _num(b, "b")
    k = a2 / a
    return {"b2": b * a2 / a, "k": k, "k2": k * k, "k3": k * k * k}


def calcular(a, a2, b):
    """Lado b' de la segunda figura, correspondiente a b."""
    return detalle(a, a2, b)["b2"]
