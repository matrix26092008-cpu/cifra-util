"""Edad exacta en años, meses y días entre una fecha de nacimiento y una fecha de referencia.

Fuente: Código Civil, artículo 5.1 (BOE-A-1889-4763, https://www.boe.es/buscar/act.php?id=BOE-A-1889-4763):
«si los plazos estuviesen fijados por meses o años, se computarán de fecha a fecha». La edad cumplida es, por tanto, el
número de años de fecha a fecha, luego los meses de fecha a fecha que quedan y por último los días sobrantes.
Convención de la calculadora (el artículo no la fija): si el mes de destino no tiene ese día (p. ej. 31 en un mes de 30),
se toma el último día de ese mes. Calendario gregoriano, fechas AAAA-MM-DD entre 1900-01-01 y 2100-12-31.
"""
import calendar
import re
from datetime import date

_RX = re.compile(r"^(\d{4})-(\d{2})-(\d{2})$")
MIN, MAX = date(1900, 1, 1), date(2100, 12, 31)


def _fecha(txt, campo):
    m = _RX.match(txt) if isinstance(txt, str) else None
    if not m:
        raise ValueError(campo)
    try:
        d = date(int(m[1]), int(m[2]), int(m[3]))
    except ValueError:
        raise ValueError(campo) from None
    if not MIN <= d <= MAX:
        raise ValueError(campo)
    return d


def _mas_meses(d, n):
    """d + n meses de fecha a fecha (día recortado al último del mes si hace falta)."""
    t = d.year * 12 + d.month - 1 + n
    a, m = divmod(t, 12)
    return date(a, m + 1, min(d.day, calendar.monthrange(a, m + 1)[1]))


def detalle(fecha_nacimiento, fecha_referencia):
    nac = _fecha(fecha_nacimiento, "fecha_nacimiento")
    ref = _fecha(fecha_referencia, "fecha_referencia")
    if ref < nac:
        raise ValueError("fecha_referencia")
    total = (ref.year - nac.year) * 12 + ref.month - nac.month
    if _mas_meses(nac, total) > ref:
        total -= 1
    anios, meses = divmod(total, 12)
    dias = (ref - _mas_meses(nac, total)).days
    ultimo = _mas_meses(nac, anios * 12)
    proximo = _mas_meses(nac, (anios + 1) * 12)
    return {"anios": anios, "meses": meses, "dias": dias, "dias_totales": (ref - nac).days,
            "dias_en_este_anio": (ref - ultimo).days, "dias_hasta_cumple": (proximo - ref).days,
            "semanas_totales": (ref - nac).days // 7, "meses_totales": total}


def calcular(fecha_nacimiento, fecha_referencia):
    """Años cumplidos; meses y días van en detalle()."""
    return detalle(fecha_nacimiento, fecha_referencia)["anios"]
