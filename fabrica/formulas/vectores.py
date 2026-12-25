"""Operaciones con dos vectores en 2D o 3D: suma, módulos, producto escalar y ángulo.

  suma = (a1 + b1, a2 + b2, a3 + b3); |v| = √(Σv²); a·b = Σ aᵢ·bᵢ
  ángulo θ = atan2(|a × b|, a·b) en grados (equivale a cos θ = a·b/(|a|·|b|)); sin definir si un vector es nulo.
En 2D («dim» = 2) la tercera componente se ignora.
La misma lógica está en fabrica/calculadoras/vectores/puro.js.
"""
import math

_MAX = 1e6


def _num(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or abs(v) > _MAX:
        raise ValueError(campo)
    return v


def detalle(dim=2, a1=None, a2=None, a3=None, b1=None, b2=None, b3=None):
    if str(dim) not in ("2", "3"):
        raise ValueError("dim")
    tres = str(dim) == "3"
    x1, x2 = _num(a1, "a1"), _num(a2, "a2")
    x3 = _num(a3, "a3") if tres else 0.0
    y1, y2 = _num(b1, "b1"), _num(b2, "b2")
    y3 = _num(b3, "b3") if tres else 0.0
    s = (x1 + y1 + 0.0, x2 + y2 + 0.0, x3 + y3 + 0.0)
    ma = math.sqrt(x1 * x1 + x2 * x2 + x3 * x3)
    mb = math.sqrt(y1 * y1 + y2 * y2 + y3 * y3)
    ms = math.sqrt(s[0] * s[0] + s[1] * s[1] + s[2] * s[2])
    esc = x1 * y1 + x2 * y2 + x3 * y3 + 0.0
    ang = None
    if ma > 0 and mb > 0:
        c1 = x2 * y3 - x3 * y2
        c2 = x3 * y1 - x1 * y3
        c3 = x1 * y2 - x2 * y1
        ang = math.degrees(math.atan2(math.sqrt(c1 * c1 + c2 * c2 + c3 * c3), esc))
    return {"resultado": esc, "escalar": esc, "s1": s[0], "s2": s[1], "s3": s[2],
            "modulo_a": ma, "modulo_b": mb, "modulo_suma": ms, "angulo": ang}


def calcular(dim=2, a1=None, a2=None, a3=None, b1=None, b2=None, b3=None):
    """Producto escalar."""
    return detalle(dim, a1, a2, a3, b1, b2, b3)["resultado"]
