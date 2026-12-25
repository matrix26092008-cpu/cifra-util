"""Presión de una fuerza perpendicular sobre una superficie y presión hidrostática.

  modo "sup":  p = F / S          F en N, S en m² (uni="m2") o en cm² (uni="cm2")
  modo "hid":  p = ρ · g · h      rho en kg/m³, g en N/kg, h en m (sin contar la presión atmosférica)
El resultado está en pascales. La misma lógica está en fabrica/calculadoras/presion_fuerza_superficie/puro.js.
"""
import math


def _num(x, campo, maximo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or not 0 < v <= maximo:
        raise ValueError(campo)
    return v


def detalle(modo=None, f=None, s=None, uni="m2", rho=None, h=None, g=None):
    if modo == "sup":
        if uni not in ("m2", "cm2"):
            raise ValueError("uni")
        f, s = _num(f, "f", 1e12), _num(s, "s", 1e12)
        p = f / (s / 10000 if uni == "cm2" else s)
    elif modo == "hid":
        rho, h, g = _num(rho, "rho", 1e5), _num(h, "h", 1e5), _num(g, "g", 100)
        p = rho * g * h
    else:
        raise ValueError("modo")
    return {"p": p, "kpa": p / 1000, "bar": p / 100000}


def calcular(modo=None, f=None, s=None, uni="m2", rho=None, h=None, g=None):
    """La presión en pascales."""
    return detalle(modo, f, s, uni, rho, h, g)["p"]
