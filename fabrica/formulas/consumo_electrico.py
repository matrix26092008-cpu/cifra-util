"""Consumo y coste eléctrico de un aparato.

Energía (Wh) = potencia (W) × horas de uso; kWh = Wh / 1.000; coste = kWh × precio del kWh.
Fuente oficial: IDAE, «Guía Práctica de la Energía. Consumo eficiente y responsable», ejemplo de la bombilla
(100 W × 5 horas/día × 365 días = 182.500 Wh; en el recibo se factura por kWh; 182.500 Wh × 0,14 €/kWh).
El precio del kWh lo pone el usuario; la calculadora no incluye término de potencia, impuestos ni alquiler de contador.
"""
PERIODOS = (("dia", 1), ("semana", 7), ("mes", 30), ("anio", 365))


def detalle(potencia_w, horas_dia, dias, precio_kwh):
    if not (potencia_w > 0 and potencia_w <= 100000):
        raise ValueError("potencia fuera de rango")
    if not (0 <= horas_dia <= 24):
        raise ValueError("horas fuera de rango")
    if not (dias == int(dias) and 1 <= dias <= 3650):
        raise ValueError("días fuera de rango")
    if not (0 <= precio_kwh <= 10):
        raise ValueError("precio fuera de rango")
    kwh_dia = potencia_w * horas_dia / 1000
    kwh = kwh_dia * dias
    return {"kwh": kwh, "coste": kwh * precio_kwh, "kwh_dia": kwh_dia, "coste_dia": kwh_dia * precio_kwh,
            "coste_hora": potencia_w / 1000 * precio_kwh,
            "periodos": [{"id": n, "dias": d, "kwh": kwh_dia * d, "coste": kwh_dia * d * precio_kwh} for n, d in PERIODOS]}


def calcular(potencia_w, horas_dia, dias, precio_kwh):
    """kWh consumidos en el total de días indicados."""
    return detalle(potencia_w, horas_dia, dias, precio_kwh)["kwh"]
