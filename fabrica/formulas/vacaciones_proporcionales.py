"""Vacaciones que corresponden por el tiempo trabajado en un año (proporción de los días naturales anuales).

Fuente (España): Estatuto de los Trabajadores, texto refundido aprobado por el Real Decreto Legislativo 2/2015
(BOE-A-2015-11430), artículo 38.1: el periodo de vacaciones anuales retribuidas será el pactado en convenio colectivo o
contrato individual y «en ningún caso la duración será inferior a treinta días naturales».

El artículo fija el mínimo anual; el reparto proporcional al tiempo trabajado (cuando no se trabaja el año completo) es el
criterio habitual, no una fórmula literal del artículo:
    generadas = días_anuales · días_trabajados / días_del_año      (365, o 366 si el año es bisiesto)
    pendientes = generadas − días_disfrutados
Sin dinero, finiquito ni impuestos. El convenio o el contrato pueden mejorar el mínimo (días_anuales ≥ 30).
El mismo método está en fabrica/calculadoras/vacaciones_proporcionales/puro.js.
"""
MINIMO_LEGAL = 30


def bisiesto(anio):
    return (anio % 4 == 0 and anio % 100 != 0) or anio % 400 == 0


def detalle(dias_trabajados, anio, dias_anuales=30, dias_disfrutados=0):
    if not (anio == int(anio) and 2000 <= anio <= 2100):
        raise ValueError("anio")
    anio = int(anio)
    dias_anio = 366 if bisiesto(anio) else 365
    if not (0 < dias_trabajados <= dias_anio):
        raise ValueError("dias_trabajados")
    if not (MINIMO_LEGAL <= dias_anuales <= 90):
        raise ValueError("dias_anuales")
    if not (0 <= dias_disfrutados <= dias_anuales):
        raise ValueError("dias_disfrutados")
    generadas = dias_anuales * dias_trabajados / dias_anio
    return {"generadas": generadas, "dias_anio": dias_anio, "pendientes": generadas - dias_disfrutados,
            "proporcion_pct": dias_trabajados / dias_anio * 100,
            "minimo_legal_proporcional": MINIMO_LEGAL * dias_trabajados / dias_anio,
            "dias_anuales": float(dias_anuales), "disfrutados": float(dias_disfrutados)}


def calcular(dias_trabajados, anio, dias_anuales=30, dias_disfrutados=0):
    """Días de vacaciones generados por el tiempo trabajado."""
    return detalle(dias_trabajados, anio, dias_anuales, dias_disfrutados)["generadas"]
