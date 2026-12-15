"""Cuánto hay que ganar al mes para comprar un coche (y precio máximo de coche con tu sueldo).

El préstamo usa el sistema francés (fuente: Banco de España, Portal del Cliente Bancario, simulador de préstamo):
https://clientebancario.bde.es/pcb/es/menu-horizontal/podemosayudarte/simuladores/simulador_prestamo_hipotecario_personal.html

    cuota = C · i / (1 − (1 + i)^−n)      i = TIN / 12 / 100, n = años · 12
Modo «directo»:  coste_mensual = cuota + seguro + combustible + mantenimiento
                 sueldo_neto_necesario = coste_mensual / (pct_ingresos / 100)
Modo «inverso»:  presupuesto = sueldo · pct_ingresos / 100;  cuota_máxima = presupuesto − gastos;
                 préstamo_máximo = cuota_máxima · (1 − (1 + i)^−n) / i;  precio_máximo = préstamo_máximo + entrada
El porcentaje de ingresos lo elige el usuario: no hay un porcentaje «recomendado» por defecto.
"""


def _factor(tin, anios):
    n = round(anios * 12)
    i = tin / 100 / 12
    return n, i


def _cuota(prestamo, tin, anios):
    n, i = _factor(tin, anios)
    if prestamo == 0:
        return 0.0
    return prestamo / n if i == 0 else prestamo * i / (1 - (1 + i) ** -n)


def _prestamo_de_cuota(cuota, tin, anios):
    n, i = _factor(tin, anios)
    return cuota * n if i == 0 else cuota * (1 - (1 + i) ** -n) / i


def detalle(modo, entrada, anios, tin, seguro, combustible, mantenimiento, pct_ingresos, precio=None, sueldo=None):
    if not (modo in ("directo", "inverso") and entrada >= 0 and 1 <= anios <= 20 and 0 <= tin <= 100
            and min(seguro, combustible, mantenimiento) >= 0 and 0 < pct_ingresos <= 100):
        raise ValueError("entrada fuera de rango")
    gastos = seguro + combustible + mantenimiento
    if modo == "directo":
        if not (precio and precio > 0 and entrada <= precio):
            raise ValueError("entrada fuera de rango")
        prestamo = precio - entrada
        cuota = _cuota(prestamo, tin, anios)
        coste = cuota + gastos
        return {"prestamo": prestamo, "cuota": cuota, "gastos": gastos, "coste_mensual": coste,
                "sueldo_necesario": coste / (pct_ingresos / 100)}
    if not (sueldo and sueldo > 0):
        raise ValueError("entrada fuera de rango")
    presupuesto = sueldo * pct_ingresos / 100
    cuota_max = max(0.0, presupuesto - gastos)
    prestamo_max = _prestamo_de_cuota(cuota_max, tin, anios)
    return {"presupuesto_mensual": presupuesto, "gastos": gastos, "cuota_maxima": cuota_max,
            "prestamo_maximo": prestamo_max, "precio_maximo": prestamo_max + entrada}


def calcular(modo, entrada, anios, tin, seguro, combustible, mantenimiento, pct_ingresos, precio=None, sueldo=None):
    """«directo»: sueldo neto mensual necesario. «inverso»: precio máximo del coche."""
    d = detalle(modo, entrada, anios, tin, seguro, combustible, mantenimiento, pct_ingresos, precio, sueldo)
    return d["sueldo_necesario"] if modo == "directo" else d["precio_maximo"]
