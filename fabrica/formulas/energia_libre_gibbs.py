"""Energía libre de Gibbs: ΔG = ΔH − T·ΔS, con ΔH en kJ/mol, ΔS en J/(mol·K) y T en K.
Temperatura de equilibrio (ΔG = 0): T = ΔH/ΔS, suponiendo ΔH y ΔS constantes."""
import math


def _num(x):
    if isinstance(x, bool):
        return None
    try:
        v = float(x)
    except (TypeError, ValueError):
        return None
    return v if math.isfinite(v) else None


def detalle(**e):
    dh, ds, t = _num(e.get("dh")), _num(e.get("ds")), _num(e.get("t"))
    if dh is None or abs(dh) > 1e7:
        raise ValueError("dh")
    if ds is None or abs(ds) > 1e7:
        raise ValueError("ds")
    if t is None or t <= 0 or t > 1e6:
        raise ValueError("t")
    tds = t * ds / 1000
    dg = dh - tds
    if abs(dg) <= 1e-9 * max(abs(dh), abs(tds)):
        dg = 0.0
    teq = dh * 1000 / ds if ds != 0 and dh != 0 and (dh > 0) == (ds > 0) else None
    if dh == 0 and ds == 0:
        regimen = "equilibrio"
    elif dh <= 0 and ds >= 0:
        regimen = "siempre"
    elif dh >= 0 and ds <= 0:
        regimen = "nunca"
    else:
        regimen = "baja" if dh < 0 else "alta"
    return {"resultado": dg, "dg": dg, "tds": tds, "dh": dh, "ds": ds, "t": t, "teq": teq,
            "signo": -1 if dg < 0 else (1 if dg > 0 else 0), "regimen": regimen}


def calcular(**e):
    return detalle(**e)["resultado"]
