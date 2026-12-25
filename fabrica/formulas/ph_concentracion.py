"""pH a partir de la concentración de iones oxonio y a la inversa.

  pH = −log10([H3O+] / c°), c° = 1 mol/L        [H3O+] = 10^(−pH) mol/L
  pOH = pKw − pH                                 [OH−] = 10^(−pOH) mol/L
modo: h (se conoce la concentración) o ph (se conoce el pH). pKw vale 14 si no se indica (valor redondeado
de clase; IAPWS R11-24 tabula 13,99 a 25 °C). La misma lógica está en fabrica/calculadoras/ph_concentracion/puro.js.
"""
import math

MODOS = ("h", "ph")


def _num(x, campo, lo, hi):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or not lo <= v <= hi:
        raise ValueError(campo)
    return v


def detalle(modo=None, h=None, ph=None, pkw=14):
    if modo not in MODOS:
        raise ValueError("modo")
    if modo == "h":
        H = _num(h, "h", 1e-16, 100)
        P = -math.log10(H)
    else:
        P = _num(ph, "ph", -2, 16)
        H = 10 ** (-P)
    K = _num(pkw, "pkw", 11, 15)
    poh = K - P
    return {"ph": P, "h": H, "poh": poh, "oh": 10 ** (-poh), "resultado": P if modo == "h" else H}


def calcular(modo=None, h=None, ph=None, pkw=14):
    """El pH (modo h) o la concentración de H3O+ en mol/L (modo ph)."""
    return detalle(modo, h, ph, pkw)["resultado"]
