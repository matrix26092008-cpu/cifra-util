"""Energía de un fotón: E = h·f = h·c/λ.

modo indica el dato de partida: f (frecuencia) o l (longitud de onda). h, c y e son los valores exactos del SI.
Unidades: uf = thz, hz; ul = nm, m. El resultado principal es la energía en eV; detalle da también julios,
frecuencia (THz) y longitud de onda (nm). La misma lógica está en fabrica/calculadoras/energia_foton/puro.js.
"""
import math

H = 6.62607015e-34       # J·s (exacto, SI)
C = 299792458.0          # m/s (exacto, SI)
E = 1.602176634e-19      # C (exacto, SI): 1 eV = E julios
FRE = {"thz": 1e12, "hz": 1.0}
LON = {"nm": 1e-9, "m": 1.0}


def _num(x, campo, factor, tope):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        n = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(n) or not 0 < n * factor <= tope:
        raise ValueError(campo)
    return n * factor


def detalle(modo=None, f=None, l=None, uf="thz", ul="nm"):
    if modo not in ("f", "l"):
        raise ValueError("modo")
    if uf not in FRE:
        raise ValueError("uf")
    if ul not in LON:
        raise ValueError("ul")
    if modo == "f":
        F = _num(f, "f", FRE[uf], 1e30)
        L = C / F
    else:
        L = _num(l, "l", LON[ul], 1e12)
        F = C / L
    j = H * F
    ev = j / E
    return {"ev": ev, "j": j, "f_thz": F / 1e12, "l_nm": L / 1e-9, "resultado": ev}


def calcular(modo=None, f=None, l=None, uf="thz", ul="nm"):
    """Energía del fotón en electronvoltios."""
    return detalle(modo, f, l, uf, ul)["resultado"]
