"""División de polinomios (grado hasta 6): cociente, resto y valor en un punto.

  P(x) = D(x)·Q(x) + R(x), con grado(R) < grado(D). División larga.
  p y d son los coeficientes de P y D, del término de mayor grado al independiente, separados por espacios o «;»
  (la coma o el punto marcan los decimales). Cada coeficiente es 0 o de valor absoluto entre 1e-6 y 1e6.
La misma lógica está en fabrica/calculadoras/division_polinomios/puro.js.
"""
import math
import re

_NUM = re.compile(r"[+-]?(\d+(\.\d*)?|\.\d+)")


def _coefs(texto, campo):
    if not isinstance(texto, str):
        raise ValueError(campo)
    trozos = [t for t in re.split(r"[ \t\r\n;]+|,(?=[ \t\r\n;]|$)", texto.replace("\u2212", "-")) if t]
    if not trozos or len(trozos) > 7:
        raise ValueError(campo)
    c = []
    for t in trozos:
        t = t.replace(",", ".", 1)
        if not _NUM.fullmatch(t):
            raise ValueError(campo)
        v = float(t)
        if v != 0 and not 1e-6 <= abs(v) <= 1e6:
            raise ValueError(campo)
        c.append(v + 0.0)
    return _recortar(c)


def _recortar(c):
    while len(c) > 1 and c[0] == 0:
        c = c[1:]
    return c


def _horner(c, x):
    s = 0.0
    for v in c:
        s = s * x + v
    return s


def detalle(p=None, d=None, x=0):
    a = _coefs(p, "p")
    b = _coefs(d, "d")
    if b[0] == 0:
        raise ValueError("cero")
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError("x")
    try:
        x = float(x)
    except (TypeError, ValueError):
        raise ValueError("x")
    if not math.isfinite(x) or abs(x) > 1e4:
        raise ValueError("x")
    r = list(a)
    q = []
    for i in range(len(a) - len(b) + 1):
        f = r[i] / b[0]
        q.append(f)
        for j, bj in enumerate(b):
            resta = f * bj
            nuevo = r[i + j] - resta
            if abs(nuevo) <= 1e-12 * (abs(r[i + j]) + abs(resta)):
                nuevo = 0.0
            r[i + j] = nuevo
    if q:
        resto = r[len(q):] or [0.0]
    else:
        q, resto = [0.0], r
    resto = _recortar(resto)
    sal = {"resultado": _horner(a, x), "cociente": q, "resto": resto, "dividendo": a, "divisor": b,
           "valor_d": _horner(b, x), "valor_q": _horner(q, x), "valor_r": _horner(resto, x),
           "raiz": -b[1] / b[0] if len(b) == 2 else None}
    for k in range(7):
        sal["q%d" % k] = q[len(q) - 1 - k] if k < len(q) else 0.0
        sal["r%d" % k] = resto[len(resto) - 1 - k] if k < len(resto) else 0.0
    return sal


def calcular(p=None, d=None, x=0):
    """Valor del dividendo en el punto: P(x)."""
    return detalle(p, d, x)["resultado"]
