"""Ondas periódicas: v = λ · f y T = 1 / f.

modo indica la magnitud que se calcula: v (velocidad), l (longitud de onda) o f (frecuencia). Las otras dos deben
ser números mayores que 0 y hasta 1e12. El periodo T (en segundos) se calcula siempre.
Unidades: uv = m_s, km_s; ul = m, cm, mm, nm; uf = hz, khz, mhz.
La misma lógica está en fabrica/calculadoras/velocidad_onda/puro.js.
"""
import math

MODOS = ("v", "l", "f")
VEL = {"m_s": 1.0, "km_s": 1000.0}                                  # m/s
LON = {"m": 1.0, "cm": 0.01, "mm": 0.001, "nm": 1e-9}               # m
FRE = {"hz": 1.0, "khz": 1000.0, "mhz": 1e6}                        # Hz


def _num(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        n = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(n) or not 0 < n <= 1e12:
        raise ValueError(campo)
    return n


def detalle(modo=None, v=None, l=None, f=None, uv="m_s", ul="m", uf="hz"):
    if modo not in MODOS:
        raise ValueError("modo")
    for campo, val, tabla in (("uv", uv, VEL), ("ul", ul, LON), ("uf", uf, FRE)):
        if val not in tabla:
            raise ValueError(campo)
    if modo == "v":
        L, F = _num(l, "l"), _num(f, "f")
        V = L * LON[ul] * F * FRE[uf] / VEL[uv]
    elif modo == "l":
        V, F = _num(v, "v"), _num(f, "f")
        L = V * VEL[uv] / (F * FRE[uf]) / LON[ul]
    else:
        V, L = _num(v, "v"), _num(l, "l")
        F = V * VEL[uv] / (L * LON[ul]) / FRE[uf]
    sal = {"v": V, "l": L, "f": F, "t": 1 / (F * FRE[uf])}
    sal["resultado"] = sal[modo]
    return sal


def calcular(modo=None, v=None, l=None, f=None, uv="m_s", ul="m", uf="hz"):
    """La magnitud indicada por modo, en la unidad elegida para ella."""
    return detalle(modo, v, l, f, uv, ul, uf)["resultado"]
