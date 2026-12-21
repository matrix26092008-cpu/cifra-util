"""Combinatoria: factorial, permutaciones, variaciones y combinaciones (con y sin repetición).

  permutaciones           P_n = n!
  variaciones             V(n,k) = n!/(n−k)!            (k ≤ n; importa el orden, sin repetir)
  variaciones con rep.    VR(n,k) = n^k
  combinaciones           C(n,k) = n!/(k!·(n−k)!)       (k ≤ n; no importa el orden, sin repetir)
  combinaciones con rep.  CR(n,k) = C(n+k−1, k)
Fuentes: currículo oficial de cada país (p. ej. programa francés de la especialidad de matemáticas de terminale: k-uplets,
n!, permutaciones y combinaciones; RD 243/2022: «técnicas de combinatoria»).
n y k enteros de 0 a 170 (n ≥ 1 en los modos con repetición); resultado hasta 10^300.
La misma lógica está en fabrica/calculadoras/combinatoria/puro.js.
"""
import math

_MODOS = ("permutaciones", "variaciones", "variaciones_rep", "combinaciones", "combinaciones_rep")


def _entero(x, campo, lo, hi):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or v != int(v) or v < lo or v > hi:
        raise ValueError(campo)
    return int(v)


def detalle(modo, n=None, k=None):
    if modo not in _MODOS:
        raise ValueError("modo")
    rep = modo.endswith("_rep")
    n = _entero(n, "n", 1 if rep else 0, 170)
    if modo == "permutaciones":
        r = math.factorial(n)
    else:
        k = _entero(k, "k", 0, 170)
        if not rep and k > n:
            raise ValueError("k_mayor")
        if modo == "variaciones":
            r = math.perm(n, k)
        elif modo == "variaciones_rep":
            r = n ** k
        elif modo == "combinaciones":
            r = math.comb(n, k)
        else:
            r = math.comb(n + k - 1, k)
    if r > 10 ** 300:
        raise ValueError("desborde")
    s = str(r)
    return {"resultado": float(r), "exacto": s, "cifras": len(s)}


def calcular(modo, n=None, k=None):
    """Número de ordenaciones o selecciones del modo elegido."""
    return detalle(modo, n, k)["resultado"]
