"""Días de preaviso y fecha límite para comunicarlo (solo días: sin importes ni impuestos).

Fuente: Estatuto de los Trabajadores (Real Decreto Legislativo 2/2015, de 23 de octubre), BOE-A-2015-11430
(https://www.boe.es/buscar/act.php?id=BOE-A-2015-11430), texto consolidado:
  - Art. 49.1.c: si el contrato de duración determinada es superior a un año, la parte que formule la denuncia está obligada a
    notificar a la otra la terminación con una antelación mínima de quince días.
  - Art. 49.1.d: en la dimisión del trabajador debe mediar el preaviso que señalen los convenios colectivos o la costumbre del
    lugar (la ley no fija un número: lo escribe la persona usuaria).
  - Art. 53.1.c y 53.2: en el despido objetivo, preaviso de quince días «computado desde la entrega de la comunicación personal
    al trabajador hasta la extinción del contrato»; durante el preaviso, licencia de seis horas semanales para buscar empleo.

    fecha de extinción = fecha de comunicación + días de preaviso      (se cuentan días naturales de calendario)

Supuestos: «temporal» (art. 49.1.c; `mas_de_un_ano` 1 o 0), «objetivo» (art. 53.1.c), «dimision» (art. 49.1.d; `dias_convenio`).
Sentido: «efectos» (la fecha dada es la de extinción y se calcula la última de comunicación) o «comunicacion» (la fecha dada es
la de comunicación y se calcula la de extinción). Fechas AAAA-MM-DD entre 1900-01-01 y 2100-12-31.
La misma lógica está en fabrica/calculadoras/preaviso_dias/puro.js.
"""
import re
from datetime import date, timedelta

_RX = re.compile(r"^(\d{4})-(\d{2})-(\d{2})$")
MIN, MAX = date(1900, 1, 1), date(2100, 12, 31)
MAX_CONVENIO = 90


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


def detalle(supuesto, sentido, fecha, mas_de_un_ano=1, dias_convenio=None):
    if supuesto not in ("temporal", "objetivo", "dimision"):
        raise ValueError("supuesto")
    if sentido not in ("efectos", "comunicacion"):
        raise ValueError("sentido")
    f = _fecha(fecha)
    horas = 0
    if supuesto == "objetivo":
        dias, horas = 15, 6
    elif supuesto == "temporal":
        if mas_de_un_ano in ("", None):
            mas_de_un_ano = 1
        if isinstance(mas_de_un_ano, bool) or mas_de_un_ano not in (0, 1, "0", "1"):
            raise ValueError("mas_de_un_ano")
        dias = 15 if int(mas_de_un_ano) == 1 else 0
    else:
        if isinstance(dias_convenio, bool) or not isinstance(dias_convenio, (int, float)) or dias_convenio != int(dias_convenio) \
                or not 0 <= dias_convenio <= MAX_CONVENIO:
            raise ValueError("dias_convenio")
        dias = int(dias_convenio)
    delta = timedelta(days=dias)
    try:
        com, efe = (f - delta, f) if sentido == "efectos" else (f, f + delta)
    except OverflowError:
        raise ValueError("fecha") from None
    if not MIN <= com <= MAX or not MIN <= efe <= MAX:
        raise ValueError("fecha")
    return {"dias": dias, "obligatorio": dias > 0, "horas_licencia_semana": horas,
            "fecha_comunicacion": com.isoformat(), "fecha_efectos": efe.isoformat(),
            "dia_semana_comunicacion": com.isoweekday(), "dia_semana_efectos": efe.isoweekday()}


def calcular(supuesto, sentido, fecha, mas_de_un_ano=1, dias_convenio=None):
    """Días de preaviso que corresponden al supuesto; las fechas van en detalle()."""
    return detalle(supuesto, sentido, fecha, mas_de_un_ano, dias_convenio)["dias"]
