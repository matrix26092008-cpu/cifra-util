"""Tercera ley de Kepler: T² = 4π²·a³/(G·M), y comparación T1²/a1³ = T2²/a2³.

modo: t (periodo), a (semieje mayor), m (masa central) o c (periodo de una segunda órbita alrededor
del mismo cuerpo). m en unidades de 10²⁴ kg, a y a2 en km, t en días de 86 400 s.
G es la constante de gravitación (CODATA, NIST). Se desprecia la masa del cuerpo que orbita.
La misma lógica está en fabrica/calculadoras/tercera_ley_kepler/puro.js.
"""
import math

G = 6.67430e-11
C_KMS = 299792.458


def _num(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or v <= 0 or v > 1e18:
        raise ValueError(campo)
    return v


def detalle(modo=None, m=None, a=None, t=None, a2=None):
    if modo not in ("t", "a", "m", "c"):
        raise ValueError("modo")
    periodo2 = razon = None
    if modo == "t":
        m, a = _num(m, "m"), _num(a, "a")
        t = 2 * math.pi * math.sqrt((a * 1000) ** 3 / (G * m * 1e24)) / 86400
    elif modo == "a":
        m, t = _num(m, "m"), _num(t, "t")
        a = (G * m * 1e24 * (t * 86400) ** 2 / (4 * math.pi ** 2)) ** (1 / 3) / 1000
    else:
        a, t = _num(a, "a"), _num(t, "t")
        m = 4 * math.pi ** 2 * (a * 1000) ** 3 / (G * (t * 86400) ** 2) / 1e24
        if modo == "c":
            a2 = _num(a2, "a2")
            razon = (a2 / a) * math.sqrt(a2 / a)
            periodo2 = t * razon
    velocidad = 2 * math.pi * a / (t * 86400)
    k = (t * 86400) ** 2 / (a * 1000) ** 3
    res = {"t": t, "a": a, "m": m, "c": periodo2}[modo]
    if not all(math.isfinite(x) and x > 0 for x in (res, t, a, m, k)) or velocidad >= C_KMS:
        raise ValueError("rango")
    d = {"resultado": res, "periodo": t, "semieje": a, "masa": m, "constante": k, "velocidad": velocidad}
    if modo == "c":
        d["periodo2"], d["razon"] = periodo2, razon
    return d


def calcular(modo=None, m=None, a=None, t=None, a2=None):
    """La magnitud que pide modo."""
    return detalle(modo, m, a, t, a2)["resultado"]
