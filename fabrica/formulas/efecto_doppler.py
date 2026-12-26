"""Efecto Doppler en el sonido: f' = f · (v ± vo) / (v ∓ vs), con el medio en reposo y movimiento en la línea que une
fuente y observador.

mf y mo (movimiento de la fuente y del observador): a = se acerca al otro, x = se aleja, r = en reposo (la velocidad
correspondiente se ignora). Velocidades como módulos en m/s, menores que la velocidad del sonido v.
La misma lógica está en fabrica/calculadoras/efecto_doppler/puro.js.
"""
import math

SIGNO = {"a": 1, "x": -1, "r": 0}


def _num(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        n = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(n) or n < 0 or n > 1e12:
        raise ValueError(campo)
    return n


def detalle(f=None, v=None, mf="r", vf=0, mo="r", vo=0):
    f = _num(f, "f")
    if f == 0:
        raise ValueError("f")
    v = _num(v, "v")
    if v == 0:
        raise ValueError("v")
    if mf not in SIGNO:
        raise ValueError("mf")
    if mo not in SIGNO:
        raise ValueError("mo")
    uf = SIGNO[mf] * (_num(vf, "vf") if mf != "r" else 0.0)
    uo = SIGNO[mo] * (_num(vo, "vo") if mo != "r" else 0.0)
    if abs(uf) >= v:
        raise ValueError("vf")
    if abs(uo) >= v:
        raise ValueError("vo")
    fo = f * (v + uo) / (v - uf)
    return {"fo": fo, "df": fo - f, "razon": fo / f, "lam0": v / f, "lam": (v - uf) / f, "resultado": fo}


def calcular(**entrada):
    """Frecuencia percibida por el observador, en hercios."""
    return detalle(**entrada)["resultado"]
