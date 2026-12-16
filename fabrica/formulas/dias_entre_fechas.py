"""Días naturales entre dos fechas, y fecha de vencimiento de un plazo en días naturales.

Fuente: Código Civil (Real Decreto de 24 de julio de 1889), artículo 5, BOE-A-1889-4763 (https://www.boe.es/buscar/act.php?id=BOE-A-1889-4763):
«1. Siempre que no se establezca otra cosa, en los plazos señalados por días, a contar de uno determinado, quedará éste excluido del
cómputo, el cual deberá empezar en el día siguiente; y si los plazos estuviesen fijados por meses o años, se computarán de fecha a
fecha. [...] 2. En el cómputo civil de los plazos no se excluyen los días inhábiles.»

    días entre dos fechas = fecha final − fecha inicial   (el día inicial se excluye; los días inhábiles cuentan)
    vencimiento de un plazo de N días = fecha de inicio + N días
Con `incluir_inicio = 1` se suma además el día inicial (convención opcional del usuario, que no es la regla del artículo 5).
Calendario gregoriano, fechas AAAA-MM-DD entre 1900-01-01 y 2100-12-31. La misma lógica está en
fabrica/calculadoras/dias_entre_fechas/puro.js.
"""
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


def detalle(modo, fecha_inicio, fecha_fin=None, dias=None, incluir_inicio=0):
    if modo not in ("entre", "sumar"):
        raise ValueError("modo")
    ini = _fecha(fecha_inicio, "fecha_inicio")
    if incluir_inicio in ("", None):
        incluir_inicio = 0
    if incluir_inicio not in (0, 1, "0", "1"):
        raise ValueError("incluir_inicio")
    inc = int(incluir_inicio)
    if modo == "entre":
        fin = _fecha(fecha_fin, "fecha_fin")
        delta = (fin - ini).days
        total = abs(delta) + inc
        sentido = 0 if delta == 0 else (1 if delta > 0 else -1)
    else:
        if isinstance(dias, bool) or not isinstance(dias, (int, float)) or dias != int(dias) or not -36500 <= dias <= 36500:
            raise ValueError("dias")
        try:
            fin = ini + timedelta(days=int(dias))
        except OverflowError:
            raise ValueError("dias") from None
        if not MIN <= fin <= MAX:
            raise ValueError("dias")
        total = abs(int(dias))
        sentido = 0 if dias == 0 else (1 if dias > 0 else -1)
    return {"dias": total, "semanas": total // 7, "dias_resto": total % 7, "sentido": sentido,
            "fecha_inicio": ini.isoformat(), "fecha_fin": fin.isoformat(),
            "dia_semana_inicio": ini.isoweekday(), "dia_semana_fin": fin.isoweekday()}


def calcular(modo, fecha_inicio, fecha_fin=None, dias=None, incluir_inicio=0):
    """Días naturales entre las fechas (modo «entre») o los días del plazo (modo «sumar»); el resto va en detalle()."""
    return detalle(modo, fecha_inicio, fecha_fin, dias, incluir_inicio)["dias"]
