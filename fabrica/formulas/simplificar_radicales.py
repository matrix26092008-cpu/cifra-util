"""Simplificar un radical: extraer factores de una raíz cuadrada, a·√n = (a·m)·√r.

Fuente: currículos oficiales de Matemáticas (p. ej. Comunidad de Madrid, Decreto 65/2022, ESO, Matemáticas B:
«Racionalización, propiedades de los radicales y aplicaciones»). Aritmética elemental:
  n = m²·r con r sin ningún factor cuadrado mayor que 1  ⇒  a·√n = (a·m)·√r   (√(u·v) = √u·√v, u, v ≥ 0).
a: coeficiente entero distinto de 0 (−10 000 a 10 000); n: radicando entero de 1 a 1 000 000 000.
La misma lógica está en fabrica/calculadoras/simplificar_radicales/puro.js.
"""
import math


def _entero(x, campo, lo, hi):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or v != int(v) or v < lo or v > hi:
        raise ValueError(campo)
    return int(v)


def _factorizar(n):
    factores, p = [], 2
    while p * p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e:
            factores.append([p, e])
        p += 1
    if n > 1:
        factores.append([n, 1])
    return factores


def detalle(n, a=1):
    a = _entero(a, "a", -10000, 10000)
    if a == 0:
        raise ValueError("a")
    n = _entero(n, "n", 1, 10 ** 9)
    factores = _factorizar(n)
    m, r = 1, 1
    for p, e in factores:
        m *= p ** (e // 2)
        r *= p ** (e % 2)
    return {"fuera": a * m, "dentro": r, "factor": m, "cuadrado": m * m, "valor": a * math.sqrt(n),
            "simplificable": m > 1, "exacta": r == 1, "factores": factores}


def calcular(n, a=1):
    """Coeficiente que queda fuera de la raíz al simplificar a·√n."""
    return detalle(n, a)["fuera"]
