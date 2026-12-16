"""Amortización parcial anticipada de un préstamo (hipoteca): reducir la cuota o reducir el plazo.

Fuente (España): Banco de España, Portal del Cliente Bancario, «Simulador de préstamo hipotecario o personal con
amortización anticipada» (sistema francés, cuotas iguales mientras no cambie el tipo, pagos mensuales): devuelve la nueva
cuota manteniendo el plazo, o el número de plazos que quedan manteniendo la cuota.
https://clientebancario.bde.es/pcb/es/menu-horizontal/podemosayudarte/simuladores/simulador_amortizacion_anticipada_prestamo.html

Datos: capital pendiente C, meses que quedan n, TIN (i = TIN/1200) y el importe X que se amortiza ahora (no se descuentan
comisiones). Cuota actual = C·i / (1 − (1+i)^−n) (si i = 0, C/n).
  · Reducir cuota: mismo n, capital C − X  →  cuota' = (C−X)·i / (1 − (1+i)^−n).
  · Reducir plazo: misma cuota, capital C − X; se simula mes a mes (interés = saldo · i) hasta saldar; la última cuota es
    la que deja el saldo en cero (si tras un pago queda menos de 0,005 € se cobra en ese pago).
Ahorro de intereses = intereses de seguir como estaba − intereses de la opción. Misma lógica en
fabrica/calculadoras/amortizacion_anticipada/puro.js.
"""


def _cuota(c, i, n):
    return 0.0 if c <= 0 else (c / n if i == 0 else c * i / (1 - (1 + i) ** -n))


def _simular(c, i, cuota, n_max):
    """Devuelve (meses, intereses, saldos a fin de cada año) pagando `cuota` cada mes hasta saldar (máx. n_max)."""
    saldo, intereses, meses, saldos = float(c), 0.0, 0, [float(c)]
    while saldo > 0.005 and meses < n_max:
        meses += 1
        it = saldo * i
        intereses += it
        saldo = saldo + it - cuota
        if saldo < 0.005:
            saldo = 0.0
        if meses % 12 == 0:
            saldos.append(saldo)
    if meses % 12 != 0:
        saldos.append(saldo)
    return meses, intereses, saldos


def detalle(capital, meses, tin, amortiza):
    if not (capital > 0 and 1 <= meses <= 600 and 0 <= tin <= 100 and 0 <= amortiza <= capital):
        raise ValueError("entrada fuera de rango")
    n = round(meses)
    i = tin / 100 / 12
    cuota = _cuota(capital, i, n)
    resto = capital - amortiza
    m0, int0, s0 = _simular(capital, i, cuota, n + 1)
    cuota_a = _cuota(resto, i, n)
    ma, int_a, sa = _simular(resto, i, cuota_a, n + 1)
    mb, int_b, sb = _simular(resto, i, cuota, n + 1)
    return {"cuota_actual": cuota, "meses_actual": m0, "intereses_actual": int0, "capital_restante": resto,
            "cuota_nueva": cuota_a, "intereses_cuota": int_a, "ahorro_cuota": int0 - int_a,
            "reduccion_cuota": cuota - cuota_a,
            "meses_nuevos": mb, "meses_ahorrados": m0 - mb, "intereses_plazo": int_b, "ahorro_plazo": int0 - int_b,
            "saldos_actual": s0, "saldos_cuota": sa, "saldos_plazo": sb}


def calcular(capital, meses, tin, amortiza):
    """Ahorro de intereses reduciendo el plazo (la opción que más intereses ahorra)."""
    return detalle(capital, meses, tin, amortiza)["ahorro_plazo"]
