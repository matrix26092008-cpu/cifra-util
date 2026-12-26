"""Velocidad de escape y velocidad orbital circular: v_e = √(2·G·M/r), v_o = √(G·M/r).

m es la masa del cuerpo central en unidades de 10²⁴ kg, r su radio en km y h la altitud sobre la
superficie en km (vacío = 0). Velocidades en km/s, periodo en minutos, g en m/s².
G es la constante de gravitación (CODATA, NIST). Sin atmósfera, sin rotación y fórmula clásica.
La misma lógica está en fabrica/calculadoras/velocidad_escape_orbital/puro.js.
"""
import math

G = 6.67430e-11
C_KMS = 299792.458


def _num(x, campo, cero=False):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or v < 0 or (v == 0 and not cero) or v > 1e15:
        raise ValueError(campo)
    return v


def detalle(m=None, r=None, h=None):
    m = _num(m, "m")
    r = _num(r, "r")
    h = 0.0 if h is None or h == "" else _num(h, "h", True)
    mu = G * m * 1e24
    d = (r + h) * 1000
    escape = math.sqrt(2 * mu / d) / 1000
    orbital = math.sqrt(mu / d) / 1000
    if not (0 < escape < C_KMS):
        raise ValueError("rango")
    periodo = 2 * math.pi * d / (orbital * 1000) / 60
    return {"resultado": escape, "escape": escape, "orbital": orbital, "periodo": periodo,
            "gravedad": mu / (d * d), "distancia": r + h}


def calcular(m=None, r=None, h=None):
    """Velocidad de escape en km/s."""
    return detalle(m, r, h)["resultado"]
