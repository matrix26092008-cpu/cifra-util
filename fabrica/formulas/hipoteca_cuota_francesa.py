"""Cuota mensual de un préstamo hipotecario por el sistema de amortización francés (cuota constante).

Fuente: Banco de España, Portal del Cliente Bancario, «Simulador de préstamo hipotecario» (hipótesis del cálculo:
sistema francés, cuotas iguales todos los meses mientras no cambie el tipo de interés, pagos mensuales).
https://clientebancario.bde.es/pcb/es/menu-horizontal/podemosayudarte/simuladores/simulador_prestamo_hipotecario_personal.html

    cuota = C · i / (1 − (1 + i)^−n)     con i = TIN / 12 / 100 y n = años · 12 (si i = 0, cuota = C / n)

La misma lógica está en fabrica/calculadoras/hipoteca_cuota_francesa/puro.js (el control de calidad comprueba que
ambas dan los mismos resultados en los casos de prueba de fabrica/formulas_calculadoras.json).
"""


def detalle(precio, ahorro, anios, tin):
    if not (precio > 0 and 0 <= ahorro <= precio and 1 <= anios <= 50 and 0 <= tin <= 100):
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
    return {"prestamo": prestamo, "cuota": cuota, "intereses_totales": total - prestamo, "total_pagado": total,
            "pct_financiado": prestamo / precio * 100, "meses": n}


def calcular(precio, ahorro, anios, tin):
    """Cuota mensual en euros."""
    return detalle(precio, ahorro, anios, tin)["cuota"]
