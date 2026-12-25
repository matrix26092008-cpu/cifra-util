"""Resistencia equivalente de 2 a 6 resistencias, en serie y en paralelo.

  Serie: R = R1 + R2 + ... + Rn      Paralelo: 1/R = 1/R1 + 1/R2 + ... + 1/Rn
conexion ("serie" o "paralelo") elige el resultado principal; n es el número de resistencias (2 a 6) y
r1..rn sus valores en ohmios, mayores que 0 y hasta 1e9.
La misma lógica está en fabrica/calculadoras/resistencias_serie_paralelo/puro.js.
"""
import math


def _num(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or not 0 < v <= 1e9:
        raise ValueError(campo)
    return v


def detalle(conexion=None, n=None, r1=None, r2=None, r3=None, r4=None, r5=None, r6=None):
    if conexion not in ("serie", "paralelo"):
        raise ValueError("conexion")
    k = _num(n, "n")
    if k != int(k) or not 2 <= k <= 6:
        raise ValueError("n")
    k = int(k)
    valores = (r1, r2, r3, r4, r5, r6)[:k]
    rs = [_num(x, "r%d" % (j + 1)) for j, x in enumerate(valores)]
    serie = 0.0
    inversa = 0.0
    for r in rs:
        serie += r
        inversa += 1 / r
    if not math.isfinite(inversa):
        raise ValueError("r1")
    paralelo = 1 / inversa
    return {"resultado": serie if conexion == "serie" else paralelo, "serie": serie, "paralelo": paralelo, "n": k}


def calcular(conexion=None, n=None, r1=None, r2=None, r3=None, r4=None, r5=None, r6=None):
    """Resistencia equivalente (ohmios) de la conexión elegida."""
    return detalle(conexion, n, r1, r2, r3, r4, r5, r6)["resultado"]
