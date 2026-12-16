"""Número de semana ISO 8601 de una fecha, y fechas de una semana ISO (lunes a domingo).

Fuente: NIST, Federal Information Processing Standards Publication 4-1 (1991), que reproduce la norma ISO 8601:1988 con su
corrección técnica 1 de 1991 (https://nvlpubs.nist.gov/nistpubs/Legacy/FIPS/fipspub4-1-1991.pdf), cláusula 3.17:
«calendar week: A seven day period within a calendar year, starting on a Monday and identified by its ordinal number within the
year; the first calendar week of the year is the one that includes the first Thursday of that year. In the Gregorian calendar,
this is equivalent to the week which includes 4 January.» Cláusula 5.2.3: la semana 01 es la primera y el lunes es el día 1.

    jueves de la semana = fecha + (4 − día de la semana ISO) días          (lunes = 1 ... domingo = 7)
    año ISO             = año de ese jueves
    semana ISO          = ⌊(día del año del jueves − 1) / 7⌋ + 1
    lunes de la semana 1 de un año = lunes de la semana que contiene el 4 de enero
Un año ISO tiene 53 semanas si su 28 de diciembre cae en semana 53 (es decir, 52 o 53 semanas; nunca otra cifra).
Modos: «fecha» (de una fecha a su semana) y «semana» (de año y semana a su lunes y domingo).
La misma lógica está en fabrica/calculadoras/semana_del_anio/puro.js.
"""
import re
from datetime import date, timedelta

_RX = re.compile(r"^(\d{4})-(\d{2})-(\d{2})$")
MIN, MAX = date(1900, 1, 1), date(2100, 12, 31)


def _fecha(txt):
    m = _RX.match(txt) if isinstance(txt, str) else None
    if not m:
        raise ValueError("fecha")
    try:
        d = date(int(m[1]), int(m[2]), int(m[3]))
    except ValueError:
        raise ValueError("fecha") from None
    if not MIN <= d <= MAX:
        raise ValueError("fecha")
    return d


def _entero(x, campo, mn, mx):
    if isinstance(x, bool) or not isinstance(x, (int, float)) or x != x or x != int(x) or not mn <= x <= mx:
        raise ValueError(campo)
    return int(x)


def _iso(d):
    """(año ISO, semana ISO) por la regla del jueves, sin usar isocalendar()."""
    jueves = d + timedelta(days=4 - d.isoweekday())
    return jueves.year, (jueves.timetuple().tm_yday - 1) // 7 + 1


def _semanas_del_anio(anio):
    return _iso(date(anio, 12, 28))[1]  # el 28 de diciembre siempre está en la última semana ISO de su año


def _lunes_semana1(anio):
    cuatro = date(anio, 1, 4)
    return cuatro - timedelta(days=cuatro.isoweekday() - 1)


def detalle(modo, fecha=None, anio=None, semana=None):
    if modo == "fecha":
        d = _fecha(fecha)
        a, s = _iso(d)
        lunes = d - timedelta(days=d.isoweekday() - 1)
        dia = d.isoweekday()
    elif modo == "semana":
        a = _entero(anio, "anio", 1900, 2100)
        n = _semanas_del_anio(a)
        s = _entero(semana, "semana", 1, 53)
        if s > n:
            raise ValueError("semana")
        lunes = _lunes_semana1(a) + timedelta(days=7 * (s - 1))
        dia = 0
    else:
        raise ValueError("modo")
    domingo = lunes + timedelta(days=6)
    return {"semana": s, "anio_iso": a, "semanas_en_anio": _semanas_del_anio(a), "dia_semana": dia,
            "lunes": lunes.isoformat(), "domingo": domingo.isoformat(),
            "jueves": (lunes + timedelta(days=3)).isoformat()}


def calcular(modo, fecha=None, anio=None, semana=None):
    """Número de semana ISO 8601 (1 a 53); el resto va en detalle()."""
    return detalle(modo, fecha, anio, semana)["semana"]
