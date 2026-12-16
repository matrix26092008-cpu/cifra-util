"""Cuánto se tarda en pagar la deuda de una tarjeta revolving con una cuota fija, y cuántos intereses se pagan.

Fuente (España): Banco de España, Portal del Cliente Bancario, simulador «Cálculo de la fecha de vencimiento de la última
cuota de una tarjeta revolving». Hipótesis del simulador: la deuda se amortiza con cuotas iguales todos los meses, mientras se
mantenga el tipo de interés, todos los meses tienen el mismo número de días, no hay más disposiciones y se cumplen todos los
vencimientos. El simulador avisa de que, si la cuota no cubre los intereses, la deuda crece y no llega a pagarse.

Método mes a mes (el mismo en fabrica/calculadoras/tarjeta_revolving/puro.js):
    interés_del_mes = saldo · i       con i = TIN/12, o i = (1+TAE)^(1/12) − 1 si se da la TAE
    pago = min(cuota, saldo + interés);  saldo ← saldo + interés − pago
Hasta saldo 0. Si la cuota no supera el interés del primer mes, la deuda no baja: error «cuota». Más de 1.200 meses: error «plazo».
"""
MAX_MESES = 1200


def _tasa_mensual(tipo, tipo_es):
    if tipo_es == "tae":
        return (1 + tipo / 100) ** (1 / 12) - 1
    return tipo / 100 / 12


def _validar(deuda, cuota, tipo, tipo_es):
    if not (deuda > 0):
        raise ValueError("deuda")
    if not (cuota > 0):
        raise ValueError("cuota")
    if not (0 <= tipo <= 100):
        raise ValueError("tipo")
    if tipo_es not in ("tin", "tae"):
        raise ValueError("tipo_es")


def serie(deuda, cuota, tipo, tipo_es="tin"):
    """Saldo al final de cada mes (el primer elemento es la deuda inicial)."""
    _validar(deuda, cuota, tipo, tipo_es)
    i = _tasa_mensual(tipo, tipo_es)
    if cuota <= deuda * i:
        raise ValueError("cuota")
    saldos = [float(deuda)]
    saldo = float(deuda)
    while saldo > 1e-7:
        if len(saldos) > MAX_MESES:
            raise ValueError("plazo")
        interes = saldo * i
        saldo = saldo + interes - min(cuota, saldo + interes)
        saldos.append(saldo if saldo > 1e-7 else 0.0)
    return saldos


def detalle(deuda, cuota, tipo, tipo_es="tin"):
    _validar(deuda, cuota, tipo, tipo_es)
    i = _tasa_mensual(tipo, tipo_es)
    if cuota <= deuda * i:
        raise ValueError("cuota")
    saldo = float(deuda)
    meses = 0
    intereses = 0.0
    ultima = 0.0
    while saldo > 1e-7:
        meses += 1
        if meses > MAX_MESES:
            raise ValueError("plazo")
        interes = saldo * i
        pago = min(cuota, saldo + interes)
        saldo = saldo + interes - pago
        intereses += interes
        ultima = pago
    return {"meses": float(meses), "anios": meses / 12, "intereses": intereses, "total_pagado": deuda + intereses,
            "ultima_cuota": ultima, "interes_mes1": deuda * i, "amortiza_mes1": cuota - deuda * i,
            "pct_intereses": intereses / (deuda + intereses) * 100}


def calcular(deuda, cuota, tipo, tipo_es="tin"):
    """Número de meses hasta saldar la deuda."""
    return detalle(deuda, cuota, tipo, tipo_es)["meses"]
