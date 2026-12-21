"""Reducción de jornada por guarda legal de un menor de doce años o cuidado de un familiar: horas, jornada nueva y salario proporcional.

Fuente: Real Decreto Legislativo 2/2015 (Estatuto de los Trabajadores), BOE-A-2015-11430, texto consolidado (actualización
25/11/2026), artículo 37.6: quien tenga a su cuidado directo a un menor de doce años (o a una persona con discapacidad o un
familiar que lo necesite) «tendrá derecho a una reducción de la jornada de trabajo diaria, con la disminución proporcional del
salario entre, al menos, un octavo y un máximo de la mitad de la duración de aquella».

    fracción reducida = horas reducidas al día / jornada diaria        (debe estar entre 1/8 y 1/2)
    salario reducido  = salario de la jornada completa · (1 − fracción)
No cubre la reducción de al menos la mitad por cáncer o enfermedad grave de un menor (art. 37.6, párrafo tercero), ni el lactante
(art. 37.4), ni el nacimiento prematuro (art. 37.5), ni complementos o cotizaciones. El salario es el bruto mensual que escribe
quien usa la calculadora; el convenio puede definir el salario proporcional con más detalle.
"""
EPS = 1e-9


def detalle(jornada_diaria, horas_reducidas, dias_semana, salario_mensual):
    num = (int, float)
    for v in (jornada_diaria, horas_reducidas, dias_semana, salario_mensual):
        if isinstance(v, bool) or not isinstance(v, num):
            raise ValueError("entrada")
    if not (1 <= jornada_diaria <= 12):
        raise ValueError("jornada_diaria")
    if not (1 <= dias_semana <= 7 and dias_semana == int(dias_semana)):
        raise ValueError("dias_semana")
    if not (0 <= salario_mensual <= 1_000_000):
        raise ValueError("salario_mensual")
    minimo, maximo = jornada_diaria / 8, jornada_diaria / 2
    if not (minimo - EPS <= horas_reducidas <= maximo + EPS):
        raise ValueError("horas_reducidas")
    f = horas_reducidas / jornada_diaria
    nueva = jornada_diaria - horas_reducidas
    return {
        "fraccion": f, "porcentaje_reduccion": f * 100,
        "horas_dia_nueva": nueva, "horas_semana_nueva": nueva * dias_semana,
        "horas_semana_actual": jornada_diaria * dias_semana,
        "salario_reducido": salario_mensual * (1 - f), "perdida_mensual": salario_mensual * f,
        "minimo_horas": minimo, "maximo_horas": maximo,
    }


def calcular(jornada_diaria, horas_reducidas, dias_semana, salario_mensual):
    """Salario bruto mensual tras la reducción."""
    return detalle(jornada_diaria, horas_reducidas, dias_semana, salario_mensual)["salario_reducido"]
