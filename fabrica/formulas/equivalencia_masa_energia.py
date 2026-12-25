"""Equivalencia masa-energía: E = m·c², con c = 299 792 458 m/s (exacta del SI).

modo: E (energía a partir de una masa), m (masa a partir de una energía) o d (energía del defecto de masa m1 − m2).
Resultado principal: J (modo E), kg (modo m), MeV (modo d).
La misma lógica está en fabrica/calculadoras/equivalencia_masa_energia/puro.js.
"""
import math

C_LUZ = 299792458
E_EL = 1.602176634e-19
U_KG = 1.66053906892e-27
U_MASA = {"kg": 1.0, "g": 1e-3, "u": U_KG}
U_ENE = {"J": 1.0, "kWh": 3.6e6, "MeV": E_EL * 1e6}


def _num(x, campo, factor, maximo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x) * factor
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or v <= 0 or v > maximo:
        raise ValueError(campo)
    return v


def detalle(modo=None, m=None, E=None, m1=None, m2=None, um="kg", uE="J"):
    if modo not in ("E", "m", "d"):
        raise ValueError("modo")
    if modo != "m" and um not in U_MASA:
        raise ValueError("um")
    if modo == "m" and uE not in U_ENE:
        raise ValueError("uE")
    if modo == "E":
        kg = _num(m, "m", U_MASA[um], 1e30)
        j = kg * C_LUZ * C_LUZ
    elif modo == "m":
        j = _num(E, "E", U_ENE[uE], 1e47)
        kg = j / C_LUZ / C_LUZ
    else:
        a = _num(m1, "m1", 1.0, 1e40)
        b = _num(m2, "m2", 1.0, 1e40)
        if b >= a:
            raise ValueError("m2")
        kg = (a - b) * U_MASA[um]
        if kg > 1e30:
            raise ValueError("m1")
        j = kg * C_LUZ * C_LUZ
    ev = j / E_EL
    d = {"j": j, "kwh": j / 3.6e6, "ev": ev, "mev": ev / 1e6, "kg": kg, "u": kg / U_KG}
    d["resultado"] = d[{"E": "j", "m": "kg", "d": "mev"}[modo]]
    return d


def calcular(**entrada):
    """J (modo E), kg (modo m) o MeV (modo d)."""
    return detalle(**entrada)["resultado"]
