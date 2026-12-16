"""Horas de trabajo efectivo de una jornada (entrada, salida y descanso no computado) y su total semanal.

Aritmética sobre horas y minutos. Referencias legales: Estatuto de los Trabajadores (Real Decreto Legislativo 2/2015, BOE-A-2015-11430):
art. 34.1, la jornada ordinaria máxima es de 40 horas semanales de trabajo efectivo de promedio en cómputo anual; art. 34.3, el número
de horas ordinarias de trabajo efectivo no podrá ser superior a nueve diarias salvo distribución distinta por convenio colectivo o
acuerdo con los representantes. Si la salida es anterior a la entrada se entiende que la jornada cruza la medianoche.
El mismo cálculo está en fabrica/calculadoras/horas_trabajadas/puro.js.
"""
import re

_HORA = re.compile(r"^([01]?[0-9]|2[0-3]):([0-5][0-9])$")
LIMITE_DIA_H = 9
LIMITE_SEMANA_H = 40


def _minutos(txt):
    m = _HORA.match(txt) if isinstance(txt, str) else None
    if not m:
        return None
    return int(m.group(1)) * 60 + int(m.group(2))


def detalle(entrada, salida, descanso_min, dias_semana):
    ini, fin = _minutos(entrada), _minutos(salida)
    if ini is None:
        raise ValueError("entrada")
    if fin is None:
        raise ValueError("salida")
    if ini == fin:
        raise ValueError("salida")
    if not (0 <= descanso_min <= 600):
        raise ValueError("descanso_min")
    if not (dias_semana == int(dias_semana) and 1 <= dias_semana <= 7):
        raise ValueError("dias_semana")
    bruto = (fin - ini) % 1440
    neto = bruto - descanso_min
    if not neto > 0:
        raise ValueError("descanso_min")
    horas = neto / 60
    return {
        "bruto_min": float(bruto),
        "minutos_dia": float(neto),
        "horas_dia": horas,
        "horas_semana": horas * dias_semana,
        "supera_9_h": horas > LIMITE_DIA_H,
        "supera_40_h": horas * dias_semana > LIMITE_SEMANA_H,
    }


def calcular(entrada, salida, descanso_min, dias_semana):
    """Horas de trabajo efectivo al día."""
    return detalle(entrada, salida, descanso_min, dias_semana)["horas_dia"]
