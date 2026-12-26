"""Temperatura de equilibrio al poner en contacto dos cuerpos o líquidos, sin pérdidas ni cambios de estado.

m1·c1·(Tf − T1) + m2·c2·(Tf − T2) = 0, luego Tf = (m1·c1·T1 + m2·c2·T2) / (m1·c1 + m2·c2).
Masas en kg y calores específicos en J/(kg·°C), ambos > 0; temperaturas en °C entre −273,15 y 1e6.
La misma lógica está en fabrica/calculadoras/temperatura_equilibrio_mezcla/puro.js.
"""
import math


def _num(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or v > 1e6:
        raise ValueError(campo)
    if campo[0] in "mc" and v <= 0:
        raise ValueError(campo)
    if campo[0] == "t" and v < -273.15:
        raise ValueError(campo)
    return v


def detalle(m1=None, c1=None, t1=None, m2=None, c2=None, t2=None):
    m1, c1, t1 = _num(m1, "m1"), _num(c1, "c1"), _num(t1, "t1")
    m2, c2, t2 = _num(m2, "m2"), _num(c2, "c2"), _num(t2, "t2")
    k1, k2 = m1 * c1, m2 * c2
    if not k1 + k2 > 0:
        raise ValueError("rango")
    tf = (k1 * t1 + k2 * t2) / (k1 + k2) + 0.0
    q = k1 * (t1 - tf) + 0.0  # calor que cede el cuerpo 1 (negativo si lo recibe)
    return {"resultado": tf, "capacidad1": k1, "capacidad2": k2, "calor": q, "kj": q / 1000,
            "dt1": tf - t1 + 0.0, "dt2": tf - t2 + 0.0}


def calcular(m1=None, c1=None, t1=None, m2=None, c2=None, t2=None):
    """Temperatura de equilibrio en °C."""
    return detalle(m1, c1, t1, m2, c2, t2)["resultado"]
