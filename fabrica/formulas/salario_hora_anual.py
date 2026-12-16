"""Conversión de salario por hora, por paga mensual y anual (bruto, sin impuestos).

Aritmética con tres datos que pone el usuario: horas por semana, número de pagas al año e importe en una de las tres unidades.
Convención de la calculadora: un año = 52 semanas de trabajo pagadas (horas al año = horas/semana × 52); la jornada se pacta
como promedio anual (Estatuto de los Trabajadores, art. 34.1, BOE) y las gratificaciones extraordinarias entran en el total
anual (art. 31). Anual = hora × horas/semana × 52 = importe de cada paga × número de pagas.
No resta cotizaciones ni IRPF: es siempre el importe bruto que escribes.
"""
UNIDADES = ("hora", "mes", "anio")
SEMANAS = 52


def detalle(unidad, importe, horas_semana, pagas):
    if unidad not in UNIDADES:
        raise ValueError("unidad no válida")
    if not (0 < importe <= 10_000_000):
        raise ValueError("importe fuera de rango")
    if not (0 < horas_semana <= 80):
        raise ValueError("horas fuera de rango")
    if not (pagas == int(pagas) and 12 <= pagas <= 16):
        raise ValueError("pagas fuera de rango")
    horas_anio = horas_semana * SEMANAS
    if unidad == "hora":
        anual = importe * horas_anio
    elif unidad == "mes":
        anual = importe * pagas
    else:
        anual = importe
    return {"anual": anual, "hora": anual / horas_anio, "paga": anual / pagas, "mensual_prorrateado": anual / 12,
            "semana": anual / SEMANAS, "horas_anio": horas_anio}


def calcular(unidad, importe, horas_semana, pagas):
    """Salario bruto anual."""
    return detalle(unidad, importe, horas_semana, pagas)["anual"]
