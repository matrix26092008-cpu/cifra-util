"""Razones trigonométricas (seno, coseno, tangente) de un ángulo y sus inversas.

  razones   sin θ, cos θ, tan θ = sin θ / cos θ (la tangente no existe si cos θ = 0).
  arcsen    θ = arcsin v  (−1 ≤ v ≤ 1), principal entre −90° y 90°; en una vuelta: θ y 180° − θ.
  arccos    θ = arccos v  (−1 ≤ v ≤ 1), principal entre 0° y 180°;  en una vuelta: θ y 360° − θ.
  arctan    θ = arctan v, principal entre −90° y 90°; en una vuelta: θ y θ + 180°.
La misma lógica está en fabrica/calculadoras/razones_trigonometricas/puro.js.
"""
import math


def _num(x, campo, tope):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not (math.isfinite(v) and abs(v) <= tope):
        raise ValueError(campo)
    return v


def _vuelta(g):
    """Ángulo en grados llevado a [0, 360)."""
    a = math.fmod(g, 360.0)
    if a < 0:
        a += 360.0
    a = round(a, 9)
    return 0.0 if a >= 360 or a == 0 else a


def _cero(v):
    return 0.0 if abs(v) < 1e-12 else v


def detalle(modo, unidad="grados", angulo=None, valor=None):
    if modo not in ("razones", "arcsen", "arccos", "arctan"):
        raise ValueError("modo")
    if unidad not in ("grados", "rad"):
        raise ValueError("unidad")
    if modo == "razones":
        t = _num(angulo, "angulo", 1e6)
        if unidad == "grados":
            grados, rad = t, t * math.pi / 180
            a = math.fmod(t, 360.0)
            if a < 0:
                a += 360.0
            if math.fmod(a, 90.0) == 0:
                k = int(a // 90) % 4
                s, c = (0.0, 1.0, 0.0, -1.0)[k], (1.0, 0.0, -1.0, 0.0)[k]
            else:
                s, c = math.sin(a * math.pi / 180), math.cos(a * math.pi / 180)
        else:
            grados, rad = t * 180 / math.pi, t
            s, c = math.sin(t), math.cos(t)
        s, c = _cero(s), _cero(c)
        tan = None if c == 0 else s / c + 0.0
        return {"resultado": s, "sen": s, "cos": c, "tan": tan, "grados": grados, "rad": rad,
                "vuelta": _vuelta(grados), "soluciones": None}
    v = _num(valor, "valor" if modo == "arctan" else "valor_1", 1e9)
    if modo != "arctan" and abs(v) > 1:
        raise ValueError("valor_1")
    rad = {"arcsen": math.asin, "arccos": math.acos, "arctan": math.atan}[modo](v) + 0.0
    g = rad * 180 / math.pi
    otra = {"arcsen": 180 - g, "arccos": -g, "arctan": g + 180}[modo]
    sols = sorted({_vuelta(g), _vuelta(otra)})
    s, c = _cero(math.sin(rad)), _cero(math.cos(rad))
    return {"resultado": g if unidad == "grados" else rad, "sen": s, "cos": c,
            "tan": None if c == 0 else s / c + 0.0, "grados": g, "rad": rad,
            "vuelta": _vuelta(g), "soluciones": sols}


def calcular(modo, unidad="grados", angulo=None, valor=None):
    """Seno del ángulo (modo razones) o ángulo principal en la unidad elegida (inversas)."""
    return detalle(modo, unidad, angulo, valor)["resultado"]
