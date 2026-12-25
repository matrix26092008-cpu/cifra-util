"""Nivel de intensidad sonora: L = 10·log10(I / I0), con I0 = 1e-12 W/m².

modo n: se da la intensidad i (W/m²) y se calcula el nivel L (dB). modo i: se da el nivel l (dB) y se calcula I.
detalle añade I/I0 y el nivel al duplicar o multiplicar por 10 la intensidad.
La misma lógica está en fabrica/calculadoras/nivel_sonoro_decibelios/puro.js.
"""
import math

I0 = 1e-12  # W/m²


def _num(x, campo, minimo, maximo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        n = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(n) or not minimo <= n <= maximo:
        raise ValueError(campo)
    return n


def detalle(modo=None, i=None, l=None):
    if modo not in ("n", "i"):
        raise ValueError("modo")
    if modo == "n":
        I = _num(i, "i", 1e-20, 1e8)
        L = 10 * math.log10(I / I0)
    else:
        L = _num(l, "l", -80, 200)
        I = I0 * 10 ** (L / 10)
    return {"l": L, "i": I, "razon": I / I0, "l2": L + 10 * math.log10(2), "l10": L + 10,
            "resultado": L if modo == "n" else I}


def calcular(modo=None, i=None, l=None):
    """Nivel en dB (modo n) o intensidad en W/m² (modo i)."""
    return detalle(modo, i, l)["resultado"]
