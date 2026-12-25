"""Derivada de un polinomio (grado hasta 6), valor en un punto y recta tangente.

  P(x) = Σ c_k·x^k  ->  P'(x) = Σ k·c_k·x^(k−1)
  Tangente en x = a:  y = m·x + n, con m = P'(a) y n = P(a) − m·a.
p son los coeficientes de P, del término de mayor grado al independiente, separados por espacios o «;»
(la coma o el punto marcan los decimales). Cada coeficiente es 0 o de valor absoluto entre 1e-6 y 1e6.
La misma lógica está en fabrica/calculadoras/derivada_polinomio/puro.js.
"""
import math
import re

_NUM = re.compile(r"[+-]?([0-9]+(\.[0-9]*)?|\.[0-9]+)")


def _coefs(texto):
    if not isinstance(texto, str):
        raise ValueError("p")
    trozos = [t for t in re.split(r"[ \t\r\n;]+|,(?=[ \t\r\n;]|$)", texto.replace("\u2212", "-")) if t]
    if not trozos or len(trozos) > 7:
        raise ValueError("p")
    c = []
    for t in trozos:
        t = t.replace(",", ".", 1)
        if not _NUM.fullmatch(t):
            raise ValueError("p")
        v = float(t)
        if v != 0 and not 1e-6 <= abs(v) <= 1e6:
            raise ValueError("p")
        c.append(v + 0.0)
    while len(c) > 1 and c[0] == 0:
        c = c[1:]
    return c


def _horner(c, x):
    s = 0.0
    for v in c:
        s = s * x + v
    return s


def detalle(p=None, x=0):
    c = _coefs(p)
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError("x")
    try:
        x = float(x)
    except (TypeError, ValueError):
        raise ValueError("x")
    if not math.isfinite(x) or abs(x) > 1e4:
        raise ValueError("x")
    g = len(c) - 1
    d = [v * (g - i) for i, v in enumerate(c[:-1])] or [0.0]
    valor = _horner(c, x)
    m = _horner(d, x)
    sal = {"pendiente": m, "valor": valor, "ordenada": valor - m * x + 0.0, "coeficientes": c, "derivada": d}
    for k in range(6):
        sal["d%d" % k] = d[len(d) - 1 - k] if k < len(d) else 0.0
    return sal


def calcular(p=None, x=0):
    """Derivada en el punto (pendiente de la tangente): P'(x)."""
    return detalle(p, x)["pendiente"]
