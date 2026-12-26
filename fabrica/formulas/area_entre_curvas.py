"""Área entre las gráficas de dos polinomios (grado hasta 5) y sus puntos de corte.

  h(x) = P(x) − Q(x); los cortes son las raíces reales de h. Área = suma de |H(v) − H(u)| en los tramos entre cortes,
  con H primitiva de h. Si a (o b) se deja vacío, se toma el primer (o el último) corte.
  p, q: coeficientes del término de mayor grado al independiente, separados por espacios o «;» (coma o punto decimal).
  Cada coeficiente es 0 o de valor absoluto entre 1e-6 y 1e6; a y b, si se dan, entre −1000 y 1000.
La misma lógica está en fabrica/calculadoras/area_entre_curvas/puro.js.
"""
import math
import re

_NUM = re.compile(r"[+-]?([0-9]+(\.[0-9]*)?|\.[0-9]+)")


def _coefs(texto, campo):
    if not isinstance(texto, str):
        raise ValueError(campo)
    trozos = [t for t in re.split(r"[ \t\r\n;]+|,(?=[ \t\r\n;]|$)", texto.replace("\u2212", "-")) if t]
    if not trozos or len(trozos) > 6:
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
    return _recorta(c)


def _recorta(c):
    while len(c) > 1 and c[0] == 0:
        c = c[1:]
    return c


def _limite(x, campo):
    if x is None or x == "":
        return None
    if isinstance(x, bool):
        raise ValueError(campo)
    try:
        x = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(x) or abs(x) > 1000:
        raise ValueError(campo)
    return x + 0.0


def _horner(c, x):
    s = 0.0
    for v in c:
        s = s * x + v
    return s


def _raices(c, lo, hi):
    """Raíces en (lo, hi): bisección en los tramos monótonos; las tangencias salen de los puntos críticos."""
    g = len(c) - 1
    if g < 1:
        return []
    criticos = _raices([c[i] * (g - i) for i in range(g)], lo, hi)
    pts = [lo] + criticos + [hi]
    escala = [abs(v) for v in c]
    sal = [r for r in criticos if abs(_horner(c, r)) <= 1e-9 * _horner(escala, abs(r))]
    for u, v in zip(pts, pts[1:]):
        fu, fv = _horner(c, u), _horner(c, v)
        if (fu < 0 < fv) or (fv < 0 < fu):
            a, b = u, v
            for _ in range(200):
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
    unicas = []
    for r in sorted(sal):
        if unicas:
            medio = (unicas[-1] + r) / 2
            if r - unicas[-1] <= 1e-6 * (1 + abs(r)) or abs(_horner(c, medio)) <= 1e-12 * _horner(escala, abs(medio)):
                if r in criticos:
                    unicas[-1] = r
                continue
        unicas.append(r)
    return unicas


def detalle(p=None, q=None, a=None, b=None):
    cp = _coefs(p, "p")
    cq = _coefs(q, "q")
    a = _limite(a, "a")
    b = _limite(b, "b")
    n = max(len(cp), len(cq))
    dif = _recorta([x - y for x, y in zip([0.0] * (n - len(cp)) + cp, [0.0] * (n - len(cq)) + cq)])
    if dif == [0.0]:
        raise ValueError("q")
    g = len(dif) - 1
    cota = 1 + max(abs(v / dif[0]) for v in dif)
    cortes = [r + 0.0 for r in _raices(dif, -cota, cota)]
    if a is None and b is None and len(cortes) < 2:
        raise ValueError("a")
    if a is None:
        if not cortes:
            raise ValueError("a")
        a = cortes[0]
    if b is None:
        if not cortes:
            raise ValueError("b")
        b = cortes[-1]
    prim = [dif[i] / (g - i + 1) for i in range(g + 1)] + [0.0]
    lo, hi = min(a, b), max(a, b)
    pts = [lo] + [r for r in cortes if lo < r < hi] + [hi]
    area = sum(abs(_horner(prim, v) - _horner(prim, u)) for u, v in zip(pts, pts[1:]))
    sal = {"resultado": area, "area": area, "integral": _horner(prim, b) - _horner(prim, a) + 0.0,
           "a": a, "b": b, "n_cortes": len(cortes), "cortes": cortes, "tramos": len(pts) - 1,
           "coefs_p": cp, "coefs_q": cq, "diferencia": dif}
    for k in range(5):
        sal["x%d" % (k + 1)] = cortes[k] if k < len(cortes) else 0.0
    return sal


def calcular(p=None, q=None, a=None, b=None):
    """Área entre las dos curvas."""
    return detalle(p, q, a, b)["resultado"]
