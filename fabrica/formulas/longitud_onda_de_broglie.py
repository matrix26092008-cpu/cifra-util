"""Longitud de onda de De Broglie (no relativista): λ = h / p, con p = m·v o p = √(2·m·Ec).

part: e (electrón), p (protón), n (neutrón) u o (otra masa m en kg). modo: v (velocidad en m/s) o k (energía cinética,
ue = ev o j). Constantes CODATA 2022 del NIST. El resultado principal va en picómetros.
La misma lógica está en fabrica/calculadoras/longitud_onda_de_broglie/puro.js.
"""
import math

H = 6.62607015e-34    # J·s (exacto)
E = 1.602176634e-19   # C (exacto): 1 eV = E julios
C = 299792458.0       # m/s (exacto)
MASA = {"e": 9.1093837139e-31, "p": 1.67262192595e-27, "n": 1.67492750056e-27}  # kg
ENE = {"ev": E, "j": 1.0}


def _num(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        n = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(n) or not 0 < n <= 1e30:
        raise ValueError(campo)
    return n


def detalle(part="e", modo="v", m=None, vel=None, ek=None, ue="ev"):
    if modo not in ("v", "k"):
        raise ValueError("modo")
    if part == "o":
        masa = _num(m, "m")
        if masa < 1e-40:
            raise ValueError("m")
    elif part in MASA:
        masa = MASA[part]
    else:
        raise ValueError("part")
    if modo == "v":
        v = _num(vel, "vel")
        if v >= C or v < 1e-20:
            raise ValueError("vel")
    else:
        if ue not in ENE:
            raise ValueError("ue")
        k = _num(ek, "ek") * ENE[ue]
        v = math.sqrt(2 * k / masa)
        if v >= C or v < 1e-20:
            raise ValueError("ek")
    p = masa * v
    lam = H / p
    return {"l_m": lam, "l_nm": lam * 1e9, "l_pm": lam * 1e12, "p": p, "v": v, "m": masa,
            "ek_ev": 0.5 * masa * v * v / E, "beta": v / C, "aviso_rel": v / C > 0.1, "resultado": lam * 1e12}


def calcular(**entrada):
    """Longitud de onda de De Broglie, en picómetros."""
    return detalle(**entrada)["resultado"]
