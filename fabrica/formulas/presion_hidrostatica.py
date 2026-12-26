"""Presión total dentro de un líquido en reposo: p = p0 + ρ·g·h, y profundidad h = (p − p0)/(ρ·g).

modo "p": se da la profundidad h (m) y se calcula la presión total. modo "h": se da la presión total p (kPa) y se
calcula la profundidad. rho en kg/m³, g en m/s², p0 (presión en la superficie) y p en kPa.
El resultado principal es la presión total en kPa (modo p) o la profundidad en m (modo h).
La misma lógica está en fabrica/calculadoras/presion_hidrostatica/puro.js.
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


def detalle(modo=None, rho=None, h=None, p=None, p0=None, g=None):
    if modo not in ("p", "h"):
        raise ValueError("modo")
    rho = _num(rho, "rho", 1e5)
    g = _num(g, "g", 100)
    p0 = _num(p0, "p0", 1e6, True)
    if modo == "p":
        h = _num(h, "h", 1e5, True)
        ph = rho * g * h / 1000
        total = p0 + ph
    else:
        total = _num(p, "p", 1e12, True)
        if total < p0:
            raise ValueError("p")
        ph = total - p0
        h = ph * 1000 / (rho * g)
    return {"ph_kpa": ph, "total_kpa": total, "h": h, "resultado": total if modo == "p" else h}


def calcular(modo=None, rho=None, h=None, p=None, p0=None, g=None):
    """Presión total en kPa (modo p) o profundidad en metros (modo h)."""
    return detalle(modo, rho, h, p, p0, g)["resultado"]
