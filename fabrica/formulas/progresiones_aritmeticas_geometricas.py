"""Progresiones aritméticas y geométricas: término n-ésimo y suma de los n primeros términos.

  aritmética:  a_n = a1 + (n − 1)·d;      S_n = n·(a1 + a_n)/2
  geométrica:  a_n = a1·r^(n − 1);        S_n = a1·(r^n − 1)/(r − 1)   (S_n = n·a1 si r = 1)
p es la diferencia d (aritmética) o la razón r (geométrica). En la geométrica, a1 ≠ 0 y r ≠ 0.
La misma lógica está en fabrica/calculadoras/progresiones_aritmeticas_geometricas/puro.js.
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


def detalle(a1=None, p=None, n=None, tipo="arit"):
    if tipo not in ("arit", "geom"):
        raise ValueError("tipo")
    a1 = _num(a1, "a1", 1e12)
    p = _num(p, "p", 1e6)
    n = _num(n, "n", 1000)
    if n < 1 or n != math.floor(n):
        raise ValueError("n")
    n = int(n)
    if tipo == "geom":
        if a1 == 0:
            raise ValueError("a1")
        if p == 0:
            raise ValueError("p")
        if math.log(abs(a1)) + n * max(0.0, math.log(abs(p))) > 660:
            raise ValueError("grande")

    def termino(k):
        return a1 + (k - 1) * p if tipo == "arit" else a1 * p ** (k - 1)

    an = termino(n)
    if tipo == "arit":
        suma = n * (a1 + an) / 2
    elif p == 1:
        suma = n * a1
    else:
        suma = a1 * (p ** n - 1) / (p - 1)
    return {"resultado": an, "suma": suma, "n": n, "primeros": [termino(k) for k in range(1, min(n, 10) + 1)]}


def calcular(a1=None, p=None, n=None, tipo="arit"):
    """Término n-ésimo a_n."""
    return detalle(a1, p, n, tipo)["resultado"]
