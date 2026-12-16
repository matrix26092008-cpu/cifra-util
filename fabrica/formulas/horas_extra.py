"""Horas extraordinarias de un periodo y margen que queda del límite anual.

Fuente oficial: Estatuto de los Trabajadores (Real Decreto Legislativo 2/2015, BOE-A-2015-11430), art. 35: son horas extraordinarias las
que se realizan sobre la duración máxima de la jornada ordinaria de trabajo (apartado 1); su número no podrá ser superior a ochenta al
año, y para quien tenga una jornada anual inferior a la jornada general de la empresa el máximo se reduce en la misma proporción que
exista entre ambas jornadas (apartado 2); art. 34.1: jornada ordinaria máxima de 40 horas semanales de promedio en cómputo anual.
Horas extra del periodo = máx(0, horas trabajadas − jornada pactada × semanas). Límite anual = 80 × jornada pactada / jornada completa.
No se computan las extra compensadas con descanso dentro de los cuatro meses siguientes (art. 35.2): esas no hay que sumarlas en «previas».
El mismo cálculo está en fabrica/calculadoras/horas_extra/puro.js.
"""
LIMITE_ANUAL_H = 80.0


def detalle(jornada_semanal, jornada_completa, semanas, horas_trabajadas, horas_extra_previas=0):
    if not (0 < jornada_semanal <= 40):
        raise ValueError("jornada_semanal")
    if not (jornada_semanal <= jornada_completa <= 40):
        raise ValueError("jornada_completa")
    if not (semanas == int(semanas) and 1 <= semanas <= 53):
        raise ValueError("semanas")
    if not (0 <= horas_trabajadas <= 168 * semanas):
        raise ValueError("horas_trabajadas")
    if not (0 <= horas_extra_previas <= 1000):
        raise ValueError("horas_extra_previas")
    ordinarias = jornada_semanal * semanas
    extras = max(0.0, horas_trabajadas - ordinarias)
    limite = LIMITE_ANUAL_H * jornada_semanal / jornada_completa
    acumuladas = horas_extra_previas + extras
    return {
        "ordinarias": ordinarias,
        "extras": extras,
        "faltan": max(0.0, ordinarias - horas_trabajadas),
        "limite_anual": limite,
        "acumuladas": acumuladas,
        "restantes": limite - acumuladas,
        "supera_limite": acumuladas > limite,
    }


def calcular(jornada_semanal, jornada_completa, semanas, horas_trabajadas, horas_extra_previas=0):
    """Horas extraordinarias del periodo."""
    return detalle(jornada_semanal, jornada_completa, semanas, horas_trabajadas, horas_extra_previas)["extras"]
