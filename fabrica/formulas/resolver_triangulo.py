"""Resolución de triángulos: rectángulos (seno, coseno, tangente) y cualesquiera (teoremas del seno y del coseno).

Lados a, b, c opuestos a los ángulos A, B, C (en grados). Modos:
  lados        a, b, c        cos A = (b² + c² − a²)/(2bc)
  lal          a, b, C        c² = a² + b² − 2ab·cos C
  ala          a, A, B        C = 180° − A − B ;  b = a·sin B / sin A
  lla          a, b, A        sin B = b·sin A / a   (0, 1 o 2 soluciones)
  rect_hip     c, A           a = c·sin A ; b = c·cos A   (C = 90°)
  rect_cat     a, A           b = a / tan A ; c = a / sin A
  rect_catetos a, b           tan A = a/b ; c = √(a² + b²)
Área = ½·a·b·sin C. Lados de 0,000001 a 10⁹; ángulos de 0,000001° a 179,999999°.
La misma lógica está en fabrica/calculadoras/resolver_triangulo/puro.js.
"""
import math

_MODOS = ("lados", "lal", "ala", "lla", "rect_hip", "rect_cat", "rect_catetos")


def _num(x, campo, lo, hi):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not (math.isfinite(v) and lo <= v <= hi):
        raise ValueError(campo)
    return v


def _lado(x, campo):
    return _num(x, campo, 1e-6, 1e9)


def _angulo(x, campo):
    return _num(x, campo, 1e-6, 180 - 1e-6)


def _sin(g):
    return math.sin(math.radians(g))


def _cos(g):
    return math.cos(math.radians(g))


def _entre(y, x):
    return math.degrees(math.atan2(y, x))


def _sol(a, b, c, A, B, C):
    return {"a": a, "b": b, "c": c, "A": A, "B": B, "C": C, "area": 0.5 * a * b * _sin(C), "perimetro": a + b + c}


def detalle(modo, a=None, b=None, c=None, A=None, B=None, C=None):
    if modo not in _MODOS:
        raise ValueError("modo")
    s2 = None
    if modo == "lados":
        a, b, c = _lado(a, "a"), _lado(b, "b"), _lado(c, "c")
        p, q, r = sorted([a, b, c])
        if r >= (p + q) * (1 - 1e-12):
            raise ValueError("desigualdad")

        def ang(o, u, v):
            return math.degrees(math.acos(max(-1.0, min(1.0, (u * u + v * v - o * o) / (2 * u * v)))))
        s = _sol(a, b, c, ang(a, b, c), ang(b, a, c), ang(c, a, b))
    elif modo == "lal":
        a, b, C = _lado(a, "a"), _lado(b, "b"), _angulo(C, "C")
        c = math.sqrt(max(0.0, a * a + b * b - 2 * a * b * _cos(C)))
        if not c > 0:
            raise ValueError("desigualdad")
        s = _sol(a, b, c, _entre(a * _sin(C), b - a * _cos(C)), _entre(b * _sin(C), a - b * _cos(C)), C)
    elif modo == "ala":
        a, A, B = _lado(a, "a"), _angulo(A, "A"), _angulo(B, "B")
        if A + B >= 180 - 1e-9:
            raise ValueError("angulos")
        C = 180 - A - B
        s = _sol(a, a * _sin(B) / _sin(A), a * _sin(C) / _sin(A), A, B, C)
    elif modo == "lla":
        a, b, A = _lado(a, "a"), _lado(b, "b"), _angulo(A, "A")
        k = b * _sin(A) / a
        if k > 1 + 1e-9:
            raise ValueError("sin_solucion")
        if k >= 1 - 1e-9:
            posibles = [90.0]
        else:
            B1 = math.degrees(math.asin(k))
            posibles = [B1, 180 - B1]
        sols = []
        for B in posibles:
            if A + B < 180 - 1e-9:
                C = 180 - A - B
                sols.append(_sol(a, b, a * _sin(C) / _sin(A), A, B, C))
        if not sols:
            raise ValueError("sin_solucion")
        s = sols[0]
        s2 = sols[1] if len(sols) > 1 else None
    elif modo == "rect_hip":
        c, A = _lado(c, "c"), _angulo(A, "A")
        if A >= 90:
            raise ValueError("agudo")
        s = _sol(c * _sin(A), c * _cos(A), c, A, 90 - A, 90.0)
    elif modo == "rect_cat":
        a, A = _lado(a, "a"), _angulo(A, "A")
        if A >= 90:
            raise ValueError("agudo")
        s = _sol(a, a * _cos(A) / _sin(A), a / _sin(A), A, 90 - A, 90.0)
    else:
        a, b = _lado(a, "a"), _lado(b, "b")
        s = _sol(a, b, math.sqrt(a * a + b * b), _entre(a, b), _entre(b, a), 90.0)
    s["resultado"] = s["area"]
    s["n_soluciones"] = 2 if s2 else 1
    for k in ("c", "B", "C", "area", "perimetro"):
        s[k + "2"] = s2[k] if s2 else None
    return s


def calcular(modo, a=None, b=None, c=None, A=None, B=None, C=None):
    """Área del triángulo (de la primera solución si hay dos)."""
    return detalle(modo, a, b, c, A, B, C)["area"]
