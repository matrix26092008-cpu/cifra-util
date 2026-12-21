"""Regla de tres simple, directa e inversa.

Fuente: currículo oficial de Matemáticas de cada país (p. ej. Real Decreto 217/2022, ESO, BOE-A-2022-4975: «Situaciones de
proporcionalidad directa e inversa»). Si A corresponde a B y se pregunta por lo que corresponde a C:
  directa  (a más, más):   B/A = X/C   →  X = B·C / A     (constante de proporcionalidad k = B/A)
  inversa  (a más, menos): A·B = C·X   →  X = A·B / C     (producto constante P = A·B)
Todas las cantidades deben ser mayores que 0. La misma lógica está en fabrica/calculadoras/regla_de_tres/puro.js.
"""
import math

_LIMITE = 1e9


def _num(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not (math.isfinite(v) and 0 < v <= _LIMITE):
        raise ValueError(campo)
    return v


def detalle(tipo, a=None, b=None, c=None):
    if tipo not in ("directa", "inversa"):
        raise ValueError("tipo")
    a, b, c = _num(a, "a"), _num(b, "b"), _num(c, "c")
    if tipo == "directa":
        x, k = b * c / a, b / a
    else:
        x, k = a * b / c, a * b
    return {"resultado": x, "constante": k, "razon": c / a, "cambio_pct": (x / b - 1) * 100}


def calcular(tipo, a=None, b=None, c=None):
    """El valor X que falta."""
    return detalle(tipo, a, b, c)["resultado"]
