"""Principio de Arquímedes: empuje, peso aparente y flotación de un cuerpo macizo en un fluido en reposo.

v en litros, rc (densidad media del cuerpo) y rf (densidad del fluido) en kg/m³, g en m/s². Fuerzas en newtons.
Si rc < rf el cuerpo flota: fracción sumergida rc/rf, el empuje iguala al peso y el peso aparente es 0.
Si rc ≥ rf el empuje es el del volumen entero y el peso aparente es peso − empuje.
El resultado principal es el empuje en equilibrio. La misma lógica está en
fabrica/calculadoras/principio_arquimedes/puro.js.
"""
import math


def _num(x, campo, maximo, cero=False):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        n = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(n) or not (0 <= n <= maximo) or (n == 0 and not cero):
        raise ValueError(campo)
    return n


def detalle(v=None, rc=None, rf=None, g=None):
    v = _num(v, "v", 1e9)
    rc = _num(rc, "rc", 1e5)
    rf = _num(rf, "rf", 1e5)
    g = _num(g, "g", 100)
    peso = rc * v / 1000 * g
    total = rf * v / 1000 * g
    if rc < rf:
        fr, empuje, aparente, estado = rc / rf, peso, 0.0, "flota"
    else:
        fr, empuje, aparente = 1.0, total, peso - total
        estado = "hunde" if rc > rf else "equilibrio"
    return {"empuje": empuje, "peso": peso, "aparente": aparente, "sumergido_pct": fr * 100,
            "v_sum": v * fr, "empuje_total": total, "estado": estado, "resultado": empuje}


def calcular(v=None, rc=None, rf=None, g=None):
    """Empuje en newtons."""
    return detalle(v, rc, rf, g)["resultado"]
