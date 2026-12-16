"""Edad ordinaria de jubilación (Régimen General) según la fecha de nacimiento y el periodo cotizado.

Fuente: texto refundido de la Ley General de la Seguridad Social (RDL 8/2015, BOE-A-2015-11724, texto consolidado,
«Última actualización publicada el 25/11/2026», https://www.boe.es/buscar/act.php?id=BOE-A-2015-11724):
  - art. 205.1.a): 67 años, o 65 con 38 años y 6 meses cotizados; sin la parte proporcional de pagas
    extraordinarias; «se tomarán años y meses completos».
  - disposición transitoria séptima: cuadro de aplicación gradual por año (2013 … 2026, «A partir del año 2027»).
Regla de cómputo de la edad, Seguridad Social (Jubilación ordinaria > Requisitos, seg-social.es):
  «El cómputo de los meses se realizará de fecha a fecha a partir de la correspondiente al nacimiento. Cuando en el mes
  del vencimiento no hubiera día equivalente al inicial del cómputo, se considerará que el cumplimiento de la edad tiene
  lugar el último día del mes.»

Año del cuadro: el del cumplimiento de la edad (hecho causante a la edad ordinaria). Se busca el primer año Y (desde 2013)
en que la fecha nacimiento + edad exigida en Y cae dentro de Y; la fila «A partir del año 2027» vale para 2027 y siguientes.
Fuera de alcance: nacidos antes de 1948 (cumplieron 65 antes de 2013: legislación anterior, DT 4.ª), jubilación anticipada
o con coeficientes reductores de edad (arts. 206, 206 bis, 207, 208 y disposiciones adicionales), regímenes especiales.
"""
import calendar
import re
from datetime import date

_RX = re.compile(r"^(\d{4})-(\d{2})-(\d{2})$")
NAC_MIN, NAC_MAX = date(1948, 1, 1), date(2010, 12, 31)

# DT 7.ª LGSS: año -> (periodo cotizado en meses para la edad de 65, edad exigida en meses si no se alcanza)
CUADRO_DT7 = {
    2013: (35 * 12 + 3, 65 * 12 + 1), 2014: (35 * 12 + 6, 65 * 12 + 2), 2015: (35 * 12 + 9, 65 * 12 + 3),
    2016: (36 * 12, 65 * 12 + 4), 2017: (36 * 12 + 3, 65 * 12 + 5), 2018: (36 * 12 + 6, 65 * 12 + 6),
    2019: (36 * 12 + 9, 65 * 12 + 8), 2020: (37 * 12, 65 * 12 + 10), 2021: (37 * 12 + 3, 66 * 12),
    2022: (37 * 12 + 6, 66 * 12 + 2), 2023: (37 * 12 + 9, 66 * 12 + 4), 2024: (38 * 12, 66 * 12 + 6),
    2025: (38 * 12 + 3, 66 * 12 + 8), 2026: (38 * 12 + 3, 66 * 12 + 10),
    2027: (38 * 12 + 6, 67 * 12),  # «A partir del año 2027» (= art. 205.1.a)
}
EDAD_REDUCIDA = 65 * 12


def _fecha(txt):
    m = _RX.match(txt) if isinstance(txt, str) else None
    if not m:
        raise ValueError("fecha_nacimiento")
    try:
        d = date(int(m[1]), int(m[2]), int(m[3]))
    except ValueError:
        raise ValueError("fecha_nacimiento") from None
    if not NAC_MIN <= d <= NAC_MAX:
        raise ValueError("fecha_nacimiento")
    return d


def _entero(v, campo, lo, hi):
    try:
        f = float(v)
    except (TypeError, ValueError):
        raise ValueError(campo) from None
    if f != f or f != int(f) or not lo <= f <= hi:
        raise ValueError(campo)
    return int(f)


def mas_meses(d, n):
    """d + n meses de fecha a fecha; si no hay día equivalente, el último día del mes (criterio de la Seguridad Social)."""
    t = d.year * 12 + d.month - 1 + n
    a, m = divmod(t, 12)
    return date(a, m + 1, min(d.day, calendar.monthrange(a, m + 1)[1]))


def edad_exigida(anio, meses_cotizados):
    """Edad ordinaria (en meses) que exige el cuadro de la DT 7.ª en un año, según los meses completos cotizados."""
    umbral, edad = CUADRO_DT7[min(anio, 2027)]
    return EDAD_REDUCIDA if meses_cotizados >= umbral else edad


def entrada(fecha_nacimiento, anios_cotizados, meses_cotizados=0):
    nac = _fecha(fecha_nacimiento)
    a = _entero(anios_cotizados, "anios_cotizados", 0, 60)
    m = _entero(meses_cotizados, "meses_cotizados", 0, 11)
    return nac, a * 12 + m


def detalle(fecha_nacimiento, anios_cotizados, meses_cotizados=0):
    nac, cot = entrada(fecha_nacimiento, anios_cotizados, meses_cotizados)
    for anio in range(2013, 2028):
        e = edad_exigida(anio, cot)
        f = mas_meses(nac, e)
        if f.year == anio or (anio == 2027 and f.year >= 2027):
            break
    umbral = CUADRO_DT7[min(anio, 2027)][0]
    return {
        "edad_meses_total": e, "edad_anios": e // 12, "edad_meses": e % 12,
        "fecha_jubilacion": f.isoformat(), "anio_jubilacion": f.year,
        "fila_cuadro": "a partir de 2027" if anio == 2027 else str(anio),
        "cotizacion_para_65_meses": umbral, "cotizacion_para_65_anios": umbral // 12, "cotizacion_para_65_meses_resto": umbral % 12,
        "jubila_a_los_65": e == EDAD_REDUCIDA, "meses_cotizados_total": cot,
        "llega_al_minimo_15_anios": cot >= 180,
    }


def calcular(fecha_nacimiento, anios_cotizados, meses_cotizados=0):
    """Edad ordinaria de jubilación en meses totales (p. ej. 804 = 67 años); años, meses y fecha en detalle()."""
    return detalle(fecha_nacimiento, anios_cotizados, meses_cotizados)["edad_meses_total"]
