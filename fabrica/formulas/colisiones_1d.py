"""Choque frontal en una dimensión, elástico o perfectamente inelástico.

  elástico:    v1 = ((m1 − m2)·u1 + 2·m2·u2)/(m1 + m2);  v2 = ((m2 − m1)·u2 + 2·m1·u1)/(m1 + m2)
  inelástico:  v1 = v2 = (m1·u1 + m2·u2)/(m1 + m2)   (los cuerpos quedan unidos)
El cuerpo 1 está a la izquierda y la derecha es positiva: solo hay choque si u1 > u2.
La misma lógica está en fabrica/calculadoras/colisiones_1d/puro.js.
"""
import math


def _num(v, nombre, tope, positivo=False):
    if isinstance(v, bool) or v is None or v == "":
        raise ValueError(nombre)
    try:
        v = float(v)
    except (TypeError, ValueError):
        raise ValueError(nombre)
    if not math.isfinite(v) or abs(v) > tope or (positivo and v <= 0):
        raise ValueError(nombre)
    return v + 0.0


def detalle(tipo="elastico", m1=None, u1=None, m2=None, u2=None):
    if tipo not in ("elastico", "inelastico"):
        raise ValueError("tipo")
    m1 = _num(m1, "m1", 1e9, True)
    u1 = _num(u1, "u1", 1e6)
    m2 = _num(m2, "m2", 1e9, True)
    u2 = _num(u2, "u2", 1e6)
    if not u1 > u2:
        raise ValueError("sin_choque")
    m = m1 + m2
    p = m1 * u1 + m2 * u2
    if tipo == "elastico":
        v1 = ((m1 - m2) * u1 + 2 * m2 * u2) / m
        v2 = ((m2 - m1) * u2 + 2 * m1 * u1) / m
    else:
        v1 = v2 = p / m
    ec_antes = 0.5 * m1 * u1 ** 2 + 0.5 * m2 * u2 ** 2
    ec_despues = 0.5 * m1 * v1 ** 2 + 0.5 * m2 * v2 ** 2
    perdida = 0.0 if tipo == "elastico" else 0.5 * m1 * m2 / m * (u1 - u2) ** 2
    return {"v1": v1 + 0.0, "v2": v2 + 0.0, "p": p + 0.0, "ec_antes": ec_antes,
            "ec_despues": ec_despues, "perdida": perdida}


def calcular(tipo="elastico", m1=None, u1=None, m2=None, u2=None):
    """Número principal: velocidad final del cuerpo 1."""
    return detalle(tipo, m1, u1, m2, u2)["v1"]
