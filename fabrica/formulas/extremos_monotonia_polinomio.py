"""Extremos relativos y monotonía de un polinomio de grado hasta 3.

  Puntos críticos: raíces de P'(x). Grado 2: x = −b/(2a). Grado 3: 3a·x² + 2b·x + c = 0.
p son los coeficientes, del término de mayor grado al independiente, separados por espacios o «;»
(la coma o el punto marcan los decimales). Cada coeficiente es 0 o de valor absoluto entre 1e-6 y 1e6.
tramos: signo de P' en cada intervalo, de izquierda a derecha (1 crece, −1 decrece, 0 constante).
La misma lógica está en fabrica/calculadoras/extremos_monotonia_polinomio/puro.js.
"""
import math
import re

_NUM = re.compile(r"[+-]?([0-9]+(\.[0-9]*)?|\.[0-9]+)")


def _coefs(texto):
    if not isinstance(texto, str):
        raise ValueError("p")
    trozos = [t for t in re.split(r"[ \t\r\n;]+|,(?=[ \t\r\n;]|$)", texto.replace("\u2212", "-")) if t]
    if not trozos or len(trozos) > 4:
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
    return s + 0.0


def _signo(v):
    return 1 if v > 0 else (-1 if v < 0 else 0)


def detalle(p=None):
    c = _coefs(p)
    g = len(c) - 1
    criticos, tramos = [], [_signo(c[0]) if g == 1 else 0]
    xmax = xmin = None
    if g == 2:
        a, b = c[0], c[1]
        x = -b / (2 * a) + 0.0
        criticos, tramos = [x], [-_signo(a), _signo(a)]
        if a > 0:
            xmin = x
        else:
            xmax = x
    elif g == 3:
        a, b, k = c[0], c[1], c[2]
        disc = 4 * b * b - 12 * a * k
        if abs(disc) <= 1e-12 * (4 * b * b + abs(12 * a * k)):
            criticos, tramos = [-b / (3 * a) + 0.0], [_signo(a), _signo(a)]
        elif disc < 0:
            tramos = [_signo(a)]
        else:
            q = -(2 * b + (1 if b >= 0 else -1) * math.sqrt(disc)) / 2
            criticos = sorted([q / (3 * a) + 0.0, k / q + 0.0])
            tramos = [_signo(a), -_signo(a), _signo(a)]
            xmax, xmin = (criticos[0], criticos[1]) if a > 0 else (criticos[1], criticos[0])
    y = lambda x: None if x is None else _horner(c, x)
    c1 = criticos[0] if criticos else None
    c2 = criticos[1] if len(criticos) > 1 else None
    return {"n_extremos": (xmax is not None) + (xmin is not None), "grado": g, "n_criticos": len(criticos),
            "x_max": xmax, "y_max": y(xmax), "x_min": xmin, "y_min": y(xmin),
            "x_c1": c1, "y_c1": y(c1), "x_c2": c2, "y_c2": y(c2), "tramos": tramos, "coeficientes": c}


def calcular(p=None):
    """Número principal: cuántos extremos relativos tiene el polinomio."""
    return detalle(p)["n_extremos"]
