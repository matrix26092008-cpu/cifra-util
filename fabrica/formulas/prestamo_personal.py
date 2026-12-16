"""Cuota, intereses y coste total de un préstamo personal o de coche por el sistema de amortización francés.

Fuente (España): Banco de España, Portal del Cliente Bancario, simulador de préstamo (hipótesis: sistema francés, cuotas
mensuales iguales mientras no cambie el tipo de interés, interés mensual = capital pendiente · TIN / 1200).
https://clientebancario.bde.es/pcb/es/menu-horizontal/podemosayudarte/simuladores/simulador_prestamo_hipotecario_personal.html

    cuota = C · i / (1 − (1 + i)^−n)     con i = TIN / 12 / 100 y n = plazo en meses (si i = 0, cuota = C / n)

Las comisiones de apertura (en euros) se suman al coste total, no a la cuota. Misma lógica en
fabrica/calculadoras/prestamo_personal/puro.js.
"""


def detalle(importe, meses, tin, comision=0):
    if not (importe > 0 and 1 <= meses <= 600 and 0 <= tin <= 100 and comision >= 0):
        raise ValueError("entrada fuera de rango")
    n = round(meses)
    i = tin / 100 / 12
    cuota = importe / n if i == 0 else importe * i / (1 - (1 + i) ** -n)
    total = cuota * n
    anual, saldo, int_a, cap_a = [], float(importe), 0.0, 0.0
    for m in range(1, n + 1):
        interes = saldo * i
        capital = cuota - interes
        saldo -= capital
        int_a += interes
        cap_a += capital
        if m % 12 == 0 or m == n:
            anual.append({"anio": (m + 11) // 12, "intereses": int_a, "capital": cap_a,
                          "saldo": max(0.0, saldo) if m == n else saldo})
            int_a = cap_a = 0.0
    return {"cuota": cuota, "n_cuotas": n, "intereses_totales": total - importe, "total_cuotas": total,
            "comision": float(comision), "coste_total": total - importe + comision, "total_pagado": total + comision,
            "anual": anual}


def calcular(importe, meses, tin, comision=0):
    """Cuota mensual."""
    return detalle(importe, meses, tin, comision)["cuota"]
