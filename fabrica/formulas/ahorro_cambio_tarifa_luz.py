"""Ahorro anual al cambiar de tarifa de luz: compara dos ofertas con su término de potencia y su término de energía.

Fuente: Comisión Nacional de los Mercados y la Competencia (CNMC), Circular 3/2020 (BOE-A-2020-1066), art. de
facturación: la facturación por potencia contratada es el resultado de multiplicar la potencia contratada (kW) por el
precio del término de potencia, prorrateado por los días del periodo de facturación; la facturación por energía es la
energía consumida (kWh) multiplicada por el precio del término de energía. https://www.boe.es/buscar/act.php?id=BOE-A-2020-1066
La CNMC (guía informativa y página «Comercialización y suministro eléctrico») explica que el término de potencia es fijo
y depende de la potencia contratada, que el de energía depende de lo consumido, que se compara por importe anual y que
conviene mirar las cláusulas de permanencia.

Aquí: coste anual = potencia · precio_potencia (€/kW·día) · 365 + consumo anual · precio_energia (€/kWh); sin impuestos
ni bono social ni otros conceptos de la factura. Ahorro anual = coste actual − coste de la oferta nueva.
"""
DIAS_ANIO = 365


def _num(x):
    return not isinstance(x, bool) and isinstance(x, (int, float)) and x == x


def _validar(potencia, consumo_anual, precio_potencia_actual, precio_energia_actual,
             precio_potencia_nueva, precio_energia_nueva, penalizacion):
    if not (_num(potencia) and 0.1 <= potencia <= 50):
        raise ValueError("potencia")
    if not (_num(consumo_anual) and 0 <= consumo_anual <= 1e6):
        raise ValueError("consumo_anual")
    for nombre, v in (("precio_potencia_actual", precio_potencia_actual), ("precio_potencia_nueva", precio_potencia_nueva)):
        if not (_num(v) and 0 <= v <= 5):
            raise ValueError(nombre)
    for nombre, v in (("precio_energia_actual", precio_energia_actual), ("precio_energia_nueva", precio_energia_nueva)):
        if not (_num(v) and 0 <= v <= 5):
            raise ValueError(nombre)
    if not (_num(penalizacion) and 0 <= penalizacion <= 1e5):
        raise ValueError("penalizacion")


def detalle(potencia, consumo_anual, precio_potencia_actual, precio_energia_actual,
            precio_potencia_nueva, precio_energia_nueva, penalizacion=0):
    _validar(potencia, consumo_anual, precio_potencia_actual, precio_energia_actual,
             precio_potencia_nueva, precio_energia_nueva, penalizacion)
    pot_act = potencia * precio_potencia_actual * DIAS_ANIO
    ene_act = consumo_anual * precio_energia_actual
    pot_nue = potencia * precio_potencia_nueva * DIAS_ANIO
    ene_nue = consumo_anual * precio_energia_nueva
    act, nue = pot_act + ene_act, pot_nue + ene_nue
    ahorro = act - nue
    if penalizacion == 0:
        meses = 0.0
    elif ahorro > 0:
        meses = penalizacion / (ahorro / 12)
    else:
        meses = None
    return {"ahorro_anual": ahorro, "ahorro_mensual": ahorro / 12,
            "coste_actual": act, "coste_nuevo": nue,
            "potencia_actual": pot_act, "energia_actual": ene_act, "potencia_nueva": pot_nue, "energia_nueva": ene_nue,
            "ahorro_porcentaje": (ahorro / act * 100) if act > 0 else 0.0,
            "ahorro_primer_anio_neto": ahorro - penalizacion, "meses_recuperar_penalizacion": meses}


def calcular(potencia, consumo_anual, precio_potencia_actual, precio_energia_actual,
             precio_potencia_nueva, precio_energia_nueva, penalizacion=0):
    """Ahorro anual en euros (negativo si la oferta nueva sale más cara)."""
    return detalle(potencia, consumo_anual, precio_potencia_actual, precio_energia_actual,
                   precio_potencia_nueva, precio_energia_nueva, penalizacion)["ahorro_anual"]
