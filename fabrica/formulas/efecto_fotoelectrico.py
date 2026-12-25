"""Efecto fotoeléctrico: h·f = W + Ec,máx; f0 = W/h; λ0 = h·c/W; e·Vfrenado = Ec,máx.

modo: dato de la luz, f (frecuencia) o l (longitud de onda). met: dato del metal, w (trabajo de extracción),
f0 (frecuencia umbral) o v (potencial de frenado medido, para obtener el trabajo de extracción).
Si h·f < W no hay emisión: Ec,máx = 0 y potencial de frenado 0.
Unidades: uf = thz, hz; ul = nm, m; uw = ev, j; f0 en THz; vs en V.
La misma lógica está en fabrica/calculadoras/efecto_fotoelectrico/puro.js.
"""
import math

H = 6.62607015e-34   # J·s (exacto, SI)
C = 299792458.0      # m/s (exacto, SI)
E = 1.602176634e-19  # C (exacto, SI): 1 eV = E julios
FRE = {"thz": 1e12, "hz": 1.0}
LON = {"nm": 1e-9, "m": 1.0}
TRA = {"ev": 1.0, "j": 1.0 / E}


def _num(x, campo, factor, tope, cero=False):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        n = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    v = n * factor
    if not math.isfinite(v) or v < 0 or v > tope or (v == 0 and not cero):
        raise ValueError(campo)
    return v


def detalle(modo=None, met="w", f=None, l=None, w=None, f0=None, vs=None, uf="thz", ul="nm", uw="ev"):
    if modo not in ("f", "l"):
        raise ValueError("modo")
    if met not in ("w", "f0", "v"):
        raise ValueError("met")
    if modo == "f":
        if uf not in FRE:
            raise ValueError("uf")
        F = _num(f, "f", FRE[uf], 1e30)
        L = C / F
    else:
        if ul not in LON:
            raise ValueError("ul")
        L = _num(l, "l", LON[ul], 1e12)
        F = C / L
    ev = H * F / E
    if met == "w":
        if uw not in TRA:
            raise ValueError("uw")
        W = _num(w, "w", TRA[uw], 1e12)
    elif met == "f0":
        W = H * _num(f0, "f0", 1e12, 1e30) / E
    else:
        W = ev - _num(vs, "vs", 1.0, 1e12, cero=True)
        if not W > 0:
            raise ValueError("vs")
    k = ev - W
    if abs(k) <= 1e-12 * ev:
        k = 0.0
    emite = k >= 0
    k = max(k, 0.0)
    F0 = W * E / H
    return {"ev": ev, "w": W, "k": k, "kj": k * E, "v_frenado": k, "f0_thz": F0 / 1e12,
            "l0_nm": C / F0 / 1e-9, "f_thz": F / 1e12, "l_nm": L / 1e-9, "emite": emite, "resultado": k}


def calcular(**entrada):
    """Energía cinética máxima de los fotoelectrones, en electronvoltios."""
    return detalle(**entrada)["resultado"]
