"""TAE de un préstamo a partir del TIN, la frecuencia de pago y las comisiones iniciales.

Fuente (España): Banco de España, Circular 5/2012 (BOE-A-2012-9058), norma decimotercera y anejo 7: la TAE es la tasa X que
iguala el valor actual de lo recibido y de lo pagado:   Σ C_k (1+X)^(−t_k) = Σ D_l (1+X)^(−s_l)
(t y s en años y fracciones de año desde la primera disposición). Hipótesis del simulador de TAE del Banco de España
(Portal del Cliente Bancario): sistema francés, cuotas iguales, primer pago un período después de la firma y el cliente
paga los gastos y comisiones de formalización en la fecha de firma.

Aquí: se reciben C en t = 0; en t = 0 se pagan las comisiones iniciales; se pagan n = años · p cuotas iguales
cuota = C · i / (1 − (1+i)^−n), con i = TIN / p, en t = k / p (k = 1..n).
La TAE X cumple:   C = comisiones + Σ_{k=1..n} cuota · (1+X)^(−k/p)
Sin comisiones tiene solución cerrada X = (1 + i)^p − 1. Con comisiones se resuelve numéricamente por BISECCIÓN
(la función es estrictamente decreciente en X): intervalo inicial [0, 1], se duplica el extremo superior hasta que el signo
cambia y se hacen 200 bisecciones. El mismo método está en fabrica/calculadoras/tae_desde_tin/puro.js.
"""

FRECUENCIAS = (1, 2, 4, 12)


def _cuota(prestamo, i, n):
    return prestamo / n if i == 0 else prestamo * i / (1 - (1 + i) ** -n)


def _valor_actual(x, cuota, n, p):
    return sum(cuota * (1 + x) ** (-k / p) for k in range(1, n + 1))


def detalle(importe, anios, tin, comisiones=0, pagos_anio=12):
    if not (importe > 0 and 0 < anios <= 50 and 0 <= tin <= 100 and 0 <= comisiones < importe
            and pagos_anio in FRECUENCIAS):
        raise ValueError("entrada fuera de rango")
    p = int(pagos_anio)
    n = round(anios * p)
    if n < 1:
        raise ValueError("entrada fuera de rango")
    i = tin / 100 / p
    cuota = _cuota(importe, i, n)
    neto = importe - comisiones          # lo que realmente se recibe en t = 0
    tae_sin = (1 + i) ** p - 1
    if comisiones == 0:
        x = tae_sin
    else:
        lo, hi = 0.0, 1.0
        while _valor_actual(hi, cuota, n, p) > neto:
            hi *= 2
        for _ in range(200):
            mid = (lo + hi) / 2
            if _valor_actual(mid, cuota, n, p) > neto:
                lo = mid
            else:
                hi = mid
        x = (lo + hi) / 2
    total_cuotas = cuota * n
    return {"tae": x * 100, "tae_sin_comisiones": tae_sin * 100, "tin": float(tin), "cuota": cuota, "n_cuotas": n,
            "intereses": total_cuotas - importe, "coste_total": total_cuotas - importe + comisiones,
            "total_pagado": total_cuotas + comisiones, "neto_recibido": neto}


def calcular(importe, anios, tin, comisiones=0, pagos_anio=12):
    """TAE en %."""
    return detalle(importe, anios, tin, comisiones, pagos_anio)["tae"]
