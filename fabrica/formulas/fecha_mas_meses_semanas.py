"""Fecha más (o menos) meses, semanas y días: aritmética de calendario gregoriano.

Fuentes (según el país, ver formulas_calculadoras.json): Código Civil español, art. 5 (BOE-A-1889-4763): «si los plazos estuviesen
fijados por meses o años, se computarán de fecha a fecha. Cuando en el mes del vencimiento no hubiera día equivalente al inicial del
cómputo, se entenderá que el plazo expira el último del mes»; BGB § 188 (2) y (3); Code civil / Justice.fr; Codice civile art. 2963.
Una semana es un periodo de siete días (NIST FIPS PUB 4-1, cláusula 3.17, que reproduce ISO 8601). Meses de 28/29, 30 o 31 días según
el calendario gregoriano (cláusulas 3.8, 3.12 y 3.21 de esa misma publicación).

    1. Se mueve el mes: mes_total = año·12 + (mes − 1) ± meses; el día se conserva («de fecha a fecha»).
    2. Si el mes de llegada no tiene ese día, se toma el último día de ese mes (regla del art. 5 CC y del § 188 (3) BGB;
       en el Reino Unido y en EE. UU. es una convención declarada, no una regla de una fuente oficial).
    3. Después se suman (o restan) semanas·7 + días.
Se calcula siempre en ese orden (meses y después días, como indica Justice.fr para «mois et jours»; para el resto es convención).
Al restar meses se aplica la misma regla de fin de mes (convención, la fuente solo la fija hacia delante).
Fechas AAAA-MM-DD entre 1900-01-01 y 2100-12-31. La misma lógica está en fabrica/calculadoras/fecha_mas_meses_semanas/puro.js.
"""
import calendar
import re
from datetime import date, timedelta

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


def _cantidad(x, campo, mx):
    if x in ("", None):
        return 0
    if isinstance(x, bool) or not isinstance(x, (int, float)) or x != int(x) or not 0 <= x <= mx:
        raise ValueError(campo)
    return int(x)


def detalle(operacion, fecha_inicio, meses=0, semanas=0, dias=0):
    if operacion not in ("sumar", "restar"):
        raise ValueError("operacion")
    ini = _fecha(fecha_inicio, "fecha_inicio")
    n_m = _cantidad(meses, "meses", 1200)
    n_s = _cantidad(semanas, "semanas", 5200)
    n_d = _cantidad(dias, "dias", 36500)
    signo = 1 if operacion == "sumar" else -1
    total = ini.year * 12 + (ini.month - 1) + signo * n_m
    anio, mes = total // 12, total % 12 + 1
    if not 1900 <= anio <= 2100:
        raise ValueError("meses")
    ultimo = calendar.monthrange(anio, mes)[1]
    ajustado = ini.day > ultimo
    tras_meses = date(anio, mes, min(ini.day, ultimo))
    try:
        fin = tras_meses + timedelta(days=signo * (7 * n_s + n_d))
    except OverflowError:
        raise ValueError("dias") from None
    if not MIN <= fin <= MAX:
        raise ValueError("dias")
    dias_total = abs((fin - ini).days)
    return {"dias": dias_total, "semanas": dias_total // 7, "dias_resto": dias_total % 7,
            "ajustado": 1 if ajustado else 0, "sentido": signo if dias_total else 0,
            "fecha_inicio": ini.isoformat(), "fecha_fin": fin.isoformat(),
            "fecha_tras_meses": tras_meses.isoformat(),
            "dia_semana_inicio": ini.isoweekday(), "dia_semana_fin": fin.isoweekday()}


def calcular(operacion, fecha_inicio, meses=0, semanas=0, dias=0):
    """Días de calendario entre la fecha de inicio y la fecha resultante; la fecha resultante va en detalle()."""
    return detalle(operacion, fecha_inicio, meses, semanas, dias)["dias"]
