"""Desarrollo de (a·x + b)^n con el binomio de Newton y el triángulo de Pascal.

  (a·x + b)^n = Σ C(n,k)·a^k·b^(n−k)·x^k,  k = 0..n
a y b son 0 o de valor absoluto entre 0,001 y 20; n es entero de 0 a 10; k (potencia de x cuyo coeficiente
se pide) es entero de 0 a n. La misma lógica está en fabrica/calculadoras/binomio_newton/puro.js.
"""
import math


def _num(v, nombre):
    if isinstance(v, bool) or v is None or v == "":
        raise ValueError(nombre)
    try:
        v = float(v)
    except (TypeError, ValueError):
        raise ValueError(nombre)
    if not math.isfinite(v):
        raise ValueError(nombre)
    return v


def _base(v, nombre):
    v = _num(v, nombre)
    if v != 0 and not 0.001 <= abs(v) <= 20:
        raise ValueError(nombre)
    return v + 0.0


def _entero(v, nombre, maximo):
    v = _num(v, nombre)
    if v != int(v) or not 0 <= v <= maximo:
        raise ValueError(nombre)
    return int(v)


def _pot(x, n):
    r = 1.0
    for _ in range(n):
        r *= x
    return r


def detalle(a=None, b=None, n=None, k=None):
    a, b = _base(a, "a"), _base(b, "b")
    n = _entero(n, "n", 10)
    k = _entero(k, "k", n)
    fila = [1]
    for _ in range(n):
        fila = [x + y for x, y in zip([0] + fila, fila + [0])]
    c = [fila[i] * _pot(a, i) * _pot(b, n - i) + 0.0 for i in range(n + 1)]
    suma = 0.0
    for v in c:
        suma += v
    sal = {"coeficiente": c[k], "binomial": fila[k], "suma": suma + 0.0, "terminos": n + 1,
           "fila": fila, "coeficientes": c[::-1]}
    for i in range(11):
        sal["c%d" % i] = c[i] if i <= n else 0.0
    return sal


def calcular(a=None, b=None, n=None, k=None):
    """Coeficiente de x^k en el desarrollo de (a·x + b)^n."""
    return detalle(a, b, n, k)["coeficiente"]
