"""Integral definida de un polinomio (grado hasta 5) entre a y b, y área entre la curva y el eje X.

  ∫ P(x) dx = F(b) − F(a), con F primitiva de P.  Área = suma de |F(v) − F(u)| en los tramos entre cambios de signo.
  p: coeficientes del término de mayor grado al independiente, separados por espacios o «;» (coma o punto decimal).
  Cada coeficiente es 0 o de valor absoluto entre 1e-6 y 1e6; a y b entre −1000 y 1000.
La misma lógica está en fabrica/calculadoras/integral_definida_polinomio/puro.js.
"""
import math
import re

_NUM = re.compile(r"[+-]?(\d+(\.\d*)?|\.\d+)")


def _coefs(texto):
    if not isinstance(texto, str):
        raise ValueError("p")
    trozos = [t for t in re.split(r"[ \t\r\n;]+|,(?=[ \t\r\n;]|$)", texto.replace("\u2212", "-")) if t]
    if not trozos or len(trozos) > 6:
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


def _limite(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        x = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(x) or abs(x) > 1000:
        raise ValueError(campo)
    return x


def _horner(c, x):
    s = 0.0
    for v in c:
        s = s * x + v
    return s


def _raices(c, lo, hi):
    """Raíces en (lo, hi): bisección en los tramos monótonos que separan las raíces de la derivada."""
    g = len(c) - 1
    if g < 1:
        return []
    pts = [lo] + _raices([c[i] * (g - i) for i in range(g)], lo, hi) + [hi]
    sal = []
    for u, v in zip(pts, pts[1:]):
        fu, fv = _horner(c, u), _horner(c, v)
        if fu == 0:
            if lo < u < hi:
                sal.append(u)
        elif (fu < 0 < fv) or (fv < 0 < fu):
            a, b = u, v
            for _ in range(100):
                m = (a + b) / 2
                fm = _horner(c, m)
                if fm == 0:
                    a = b = m
                    break
                if (fm < 0) == (fu < 0):
                    a = m
                else:
                    b = m
            sal.append((a + b) / 2)
    return sorted(set(sal))


def detalle(p=None, a=None, b=None):
    c = _coefs(p)
    a = _limite(a, "a")
    b = _limite(b, "b")
    g = len(c) - 1
    prim = [c[i] / (g - i + 1) for i in range(g + 1)] + [0.0]
    lo, hi = min(a, b), max(a, b)
    pts = [lo] + [r for r in _raices(c, lo, hi) if lo < r < hi] + [hi]
    pos = neg = 0.0
    cortes = []
    signo, fin = 0, lo
    for u, v in zip(pts, pts[1:]):
        dif = _horner(prim, v) - _horner(prim, u)
        if dif > 0:
            pos += dif
        else:
            neg -= dif
        if v - u <= 1e-7 * (1 + abs(u)):
            continue
        m = (u + v) / 2
        pm = _horner(c, m)
        if abs(pm) <= 1e-12 * _horner([abs(k) for k in c], abs(m)):
            continue
        s = 1 if pm > 0 else -1
        if signo and s != signo:
            cortes.append((fin + u) / 2)
        signo, fin = s, v
    fa, fb = _horner(prim, a), _horner(prim, b)
    res = fb - fa + 0.0
    sal = {"resultado": res, "area": pos + neg, "positiva": pos, "negativa": neg, "n_cortes": len(cortes),
           "cortes": cortes, "coefs": c, "primitiva": prim, "Fa": fa, "Fb": fb,
           "valor_medio": res / (b - a) if a != b else _horner(c, a)}
    for k in range(5):
        sal["x%d" % (k + 1)] = cortes[k] if k < len(cortes) else 0.0
    return sal


def calcular(p=None, a=None, b=None):
    """Valor de la integral definida entre a y b."""
    return detalle(p, a, b)["resultado"]
