"""Cuota mensual de un préstamo hipotecario por el sistema de amortización francés (cuota constante).

Fuente (España): Banco de España, Portal del Cliente Bancario, «Simulador de préstamo hipotecario» (hipótesis del cálculo:
sistema francés, cuotas iguales todos los meses mientras no cambie el tipo de interés, pagos mensuales).
https://clientebancario.bde.es/pcb/es/menu-horizontal/podemosayudarte/simuladores/simulador_prestamo_hipotecario_personal.html

    cuota = C · i / (1 − (1 + i)^−n)     con i = TIN / 12 / 100 y n = años · 12 (si i = 0, cuota = C / n)

La misma lógica está en fabrica/calculadoras/hipoteca_cuota_francesa/puro.js (el control de calidad comprueba que
ambas dan los mismos resultados en los casos de prueba de fabrica/formulas_calculadoras.json).
"""


def detalle(precio, ahorro, anios, tin, ingresos=None, otras_deudas=0):
    """`ingresos` (opcional) son los ingresos mensuales con los que se compara la cuota para el indicador de esfuerzo:
    (cuota + otras_deudas) / ingresos · 100. Cada país decide qué ingresos (brutos, netos) y qué límite muestra la página."""
    if not (precio > 0 and 0 <= ahorro <= precio and 1 <= anios <= 50 and 0 <= tin <= 100):
        raise ValueError("entrada fuera de rango")
    if ingresos is not None and not (ingresos > 0 and otras_deudas >= 0):
        raise ValueError("entrada fuera de rango")
    prestamo = precio - ahorro
    n = round(anios * 12)
    i = tin / 100 / 12
    if prestamo == 0:
        cuota = 0.0
    elif i == 0:
        cuota = prestamo / n
    else:
        cuota = prestamo * i / (1 - (1 + i) ** -n)
    total = cuota * n
    # Saldo pendiente e intereses acumulados al final de cada año (y al final del plazo), mes a mes
    anual, saldo, acum = [], float(prestamo), 0.0
    for m in range(1, n + 1):
        interes = saldo * i
        saldo = saldo + interes - cuota
        acum += interes
        if m % 12 == 0 or m == n:
            anual.append({"anio": m / 12, "saldo": max(0.0, saldo) if m == n else saldo, "intereses_acum": acum})
    esfuerzo = None if ingresos is None else (cuota + otras_deudas) / ingresos * 100
    return {"prestamo": prestamo, "cuota": cuota, "intereses_totales": total - prestamo, "total_pagado": total,
            "pct_financiado": prestamo / precio * 100, "meses": n, "esfuerzo_pct": esfuerzo, "anual": anual}


def calcular(precio, ahorro, anios, tin, ingresos=None, otras_deudas=0):
    """Cuota mensual en la moneda del precio."""
    return detalle(precio, ahorro, anios, tin, ingresos, otras_deudas)["cuota"]
