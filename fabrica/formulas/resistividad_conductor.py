"""Resistencia de un conductor uniforme: R = ρ · L / S.

modo "r" (datos ρ, L, S), "rho" (R, L, S), "l" (R, ρ, S) o "s" (R, ρ, L).
ρ la escribe el usuario; urho es su unidad: "mm2" (Ω·mm²/m) u "m" (Ω·m). L en metros y S en mm².
La misma lógica está en fabrica/calculadoras/resistividad_conductor/puro.js.
"""
import math

MODOS = ("r", "rho", "l", "s")
URHO = {"mm2": 1.0, "m": 1e6}  # factor a Ω·mm²/m


def _num(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or not 0 < v <= 1e12:
        raise ValueError(campo)
    return v


def detalle(modo=None, rho=None, l=None, s=None, r=None, urho="mm2"):
    if modo not in MODOS:
        raise ValueError("modo")
    if urho not in URHO:
        raise ValueError("urho")
    if modo == "r":
        p, L, S = _num(rho, "rho") * URHO[urho], _num(l, "l"), _num(s, "s")
        R = p * L / S
    elif modo == "rho":
        R, L, S = _num(r, "r"), _num(l, "l"), _num(s, "s")
        p = R * S / L
    elif modo == "l":
        R, p, S = _num(r, "r"), _num(rho, "rho") * URHO[urho], _num(s, "s")
        L = R * S / p
    else:
        R, p, L = _num(r, "r"), _num(rho, "rho") * URHO[urho], _num(l, "l")
        S = p * L / R
    sal = {"r_ohm": R, "rho_mm2": p, "rho_m": p / 1e6, "l_m": L, "s_mm2": S}
    sal["resultado"] = sal[{"r": "r_ohm", "rho": "rho_mm2", "l": "l_m", "s": "s_mm2"}[modo]]
    return sal


def calcular(**entrada):
    """R en Ω, ρ en Ω·mm²/m, L en m o S en mm², según el modo."""
    return detalle(**entrada)["resultado"]
