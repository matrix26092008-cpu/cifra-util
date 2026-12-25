"""Tasa de variación media de una función polinómica (grado hasta 6) entre dos puntos y recta secante.

  TVM = (f(x2) − f(x1)) / (x2 − x1);  secante: y = m·x + n, con m = TVM y n = f(x1) − m·x1.
p son los coeficientes de f, del término de mayor grado al independiente, separados por espacios o «;»
(la coma o el punto marcan los decimales). Cada coeficiente es 0 o de valor absoluto entre 1e-6 y 1e6.
x1 y x2 van de −10000 a 10000 y distan al menos 0,000001.
La misma lógica está en fabrica/calculadoras/tasa_variacion_media/puro.js.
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


def _punto(x, nombre):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(nombre)
    try:
        x = float(x)
    except (TypeError, ValueError):
        raise ValueError(nombre)
    if not math.isfinite(x) or abs(x) > 1e4:
        raise ValueError(nombre)
    return x


def detalle(p=None, x1=None, x2=None):
    c = _coefs(p)
    x1, x2 = _punto(x1, "x1"), _punto(x2, "x2")
    dx = x2 - x1
    if abs(dx) < 1e-6:
        raise ValueError("x2")
    f1, f2 = _horner(c, x1), _horner(c, x2)
    dy = f2 - f1
    m = dy / dx + 0.0
    return {"tasa": m, "f1": f1, "f2": f2, "dx": dx, "dy": dy, "ordenada": f1 - m * x1 + 0.0, "coeficientes": c}


def calcular(p=None, x1=None, x2=None):
    """Tasa de variación media de f en el intervalo de extremos x1 y x2."""
    return detalle(p, x1, x2)["tasa"]
