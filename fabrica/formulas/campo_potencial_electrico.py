"""Campo y potencial eléctrico de una carga puntual, y campo uniforme entre dos placas (vacío).

  puntual:  E = k·|q| / r²      V = k·q / r (V = 0 en el infinito)      k = 1 / (4·π·ε0)
  uniforme: E = |U| / d         (U: diferencia de potencial; d: separación)
ε0 = 8,854 187 8188·10^-12 F/m (CODATA, NIST). Cargas en C, mC, uC o nC; distancias en m, cm o mm; tensión en V o kV.
El resultado es el módulo de E en V/m (= N/C). «signo»: 1 el campo sale de la carga, -1 entra, 0 no hay carga.
La misma lógica está en fabrica/calculadoras/campo_potencial_electrico/puro.js.
"""
import math

EPS0 = 8.8541878188e-12
UQ = {"c": 1.0, "mc": 1e-3, "uc": 1e-6, "nc": 1e-9}
UR = {"m": 1.0, "cm": 1e-2, "mm": 1e-3}
UU = {"v": 1.0, "kv": 1e3}


def _num(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or abs(v) > 1e9:
        raise ValueError(campo)
    return v


def detalle(modo="p", q=None, r=None, u=None, d=None, uq="nc", ur="cm", uu="v", ud="cm"):
    if modo == "p":
        if uq not in UQ:
            raise ValueError("q")
        if ur not in UR:
            raise ValueError("r")
        carga = _num(q, "q") * UQ[uq]
        dist = _num(r, "r") * UR[ur]
        if not dist >= 1e-15:
            raise ValueError("r")
        k = 1 / (4 * math.pi * EPS0)
        e = k * abs(carga) / (dist * dist)
        signo = 0 if carga == 0 else (1 if carga > 0 else -1)
        return {"resultado": e, "v": k * carga / dist if carga else 0.0, "signo": signo, "k": k, "dist_m": dist}
    if modo == "u":
        if uu not in UU:
            raise ValueError("u")
        if ud not in UR:
            raise ValueError("d")
        tension = _num(u, "u") * UU[uu]
        dist = _num(d, "d") * UR[ud]
        if not dist >= 1e-15:
            raise ValueError("d")
        return {"resultado": abs(tension) / dist, "v": tension, "dist_m": dist}
    raise ValueError("modo")


def calcular(modo="p", q=None, r=None, u=None, d=None, uq="nc", ur="cm", uu="v", ud="cm"):
    """Módulo del campo eléctrico en V/m."""
    return detalle(modo, q, r, u, d, uq, ur, uu, ud)["resultado"]
