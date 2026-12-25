"""Transformador ideal (sin pérdidas): tensiones, espiras, corrientes y potencia.

  Vp / Vs = Np / Ns      Vp · Ip = Vs · Is  (de ambas: Ip / Is = Ns / Np)
modo "vs": con Vp, Np y Ns se calcula Vs. modo "ns": con Vp, Vs y Np se calcula Ns (puede no salir entero).
isec es la corriente del secundario (0 = secundario en vacío). Valores eficaces en corriente alterna.
La misma lógica está en fabrica/calculadoras/transformador_electrico/puro.js.
"""
import math

MODOS = ("vs", "ns")


def _num(x, campo, minimo=None, maximo=1e9, entero=False):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or v > maximo or (v < minimo if minimo is not None else v <= 0):
        raise ValueError(campo)
    if entero and v != int(v):
        raise ValueError(campo)
    return v


def detalle(modo=None, vp=None, np=None, ns=None, vs=None, isec=None):
    if modo not in MODOS:
        raise ValueError("modo")
    vp = _num(vp, "vp")
    np = _num(np, "np", 1, 1e7, True)
    if modo == "vs":
        ns = _num(ns, "ns", 1, 1e7, True)
        vs = vp * ns / np
    else:
        vs = _num(vs, "vs")
        ns = np * vs / vp
    isec = _num(isec, "isec", 0)
    ip = isec * ns / np
    tipo = 0 if math.isclose(ns, np, rel_tol=1e-12) else (1 if ns > np else -1)
    sal = {"vp": vp, "vs": vs, "np": np, "ns": ns, "ip": ip, "isec": isec, "p": vs * isec,
           "relacion": np / ns, "m": ns / np, "tipo": tipo}
    sal["resultado"] = sal[modo]
    return sal


def calcular(modo=None, vp=None, np=None, ns=None, vs=None, isec=None):
    """Vs (modo "vs") o Ns (modo "ns")."""
    return detalle(modo, vp, np, ns, vs, isec)["resultado"]
