"""Moles, masa y masa molar: n = m / M, y número de entidades N = n · N_A (N_A exacta del SI).

modo indica la magnitud que se calcula: n (cantidad de sustancia, mol), m (masa) o M (masa molar, g/mol).
Las otras dos deben ser números mayores que 0 y hasta 1e12. um = mg, g, kg.
La misma lógica está en fabrica/calculadoras/moles_masa_molar/puro.js.
"""
import math

MODOS = ("n", "m", "M")
MASA = {"mg": 0.001, "g": 1.0, "kg": 1000.0}   # g
AVOGADRO = 6.02214076e23                       # mol⁻¹, valor exacto (BIPM)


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


def detalle(modo=None, n=None, m=None, M=None, um="g"):
    if modo not in MODOS:
        raise ValueError("modo")
    if um not in MASA:
        raise ValueError("um")
    if modo == "n":
        masa, mm = _num(m, "m"), _num(M, "M")
        mol = masa * MASA[um] / mm
    elif modo == "m":
        mol, mm = _num(n, "n"), _num(M, "M")
        masa = mol * mm / MASA[um]
    else:
        masa, mol = _num(m, "m"), _num(n, "n")
        mm = masa * MASA[um] / mol
    sal = {"n": mol, "m": masa, "M": mm, "N": mol * AVOGADRO, "N_e23": mol * AVOGADRO / 1e23}
    sal["resultado"] = sal[modo]
    return sal


def calcular(modo=None, n=None, m=None, M=None, um="g"):
    """La magnitud indicada por modo (n en mol, m en la unidad um, M en g/mol)."""
    return detalle(modo, n, m, M, um)["resultado"]
