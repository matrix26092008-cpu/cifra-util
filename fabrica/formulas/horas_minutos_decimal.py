"""Horas y minutos a horas decimales, y horas decimales a horas, minutos y segundos.

Fuentes (según el país, ver formulas_calculadoras.json): unidades de tiempo fuera del SI de uso aceptado, con
«1 min = 60 s» y «1 h = 60 min = 3600 s»: Real Decreto 2032/2009 (BOE-A-2010-927, tabla 6), NIST SP 811 (2008, tabla 6) y
Folleto del SI, 9.ª edición (BIPM, 2019). El resto es aritmética.

    horas decimales   = horas + minutos / 60              (modo «a_decimal»; minutos de 0 a 59)
    segundos totales  = redondeo al segundo de (horas decimales × 3600)   (modo «a_horas»; el .5 sube)
    horas = ⌊s / 3600⌋ ; minutos = ⌊(s mod 3600) / 60⌋ ; segundos = s mod 60
    fracción de hora  = (minutos × 60 + segundos) / 3600
«decimal_2» es el valor redondeado a 2 decimales (convención de presentación, .5 sube). El número principal de calcular() son los
minutos totales. La misma lógica está en fabrica/calculadoras/horas_minutos_decimal/puro.js.
"""
import math

MAX_HORAS = 9999


def _num(x, campo, mn, mx, entero):
    if x in ("", None):
        return 0
    if isinstance(x, bool) or not isinstance(x, (int, float)) or x != x or not mn <= x <= mx:
        raise ValueError(campo)
    if entero and x != int(x):
        raise ValueError(campo)
    return int(x) if entero else x


def detalle(modo, horas=0, minutos=0, decimal=0):
    if modo == "a_decimal":
        h = _num(horas, "horas", 0, MAX_HORAS, True)
        m = _num(minutos, "minutos", 0, 59, True)
        dec = h + m / 60
        total_s = h * 3600 + m * 60
    elif modo == "a_horas":
        dec = _num(decimal, "decimal", 0, MAX_HORAS, False)
        total_s = math.floor(dec * 3600 + 0.5)
        h, m = total_s // 3600, (total_s % 3600) // 60
    else:
        raise ValueError("modo")
    return {"decimal": dec, "decimal_2": math.floor(dec * 100 + 0.5) / 100, "horas": h, "minutos": m, "segundos": total_s % 60,
            "minutos_totales": total_s / 60 if modo == "a_horas" else h * 60 + m, "segundos_totales": total_s,
            "fraccion": ((m * 60) + total_s % 60) / 3600}


def calcular(modo, horas=0, minutos=0, decimal=0):
    """Minutos totales; las horas decimales y el desglose van en detalle()."""
    return detalle(modo, horas, minutos, decimal)["minutos_totales"]
