"""Ratio de endeudamiento: porcentaje de los ingresos netos mensuales que se destina a pagar deudas.

Fuente (España): Banco de España, Portal del Cliente Bancario, «Consultas frecuentes» → «Capacidad de endeudamiento»: es el
porcentaje de ingresos netos que pueden destinarse al pago de deudas, con sus intereses, y «no debería sobrepasar el 40 % de
los ingresos netos mensuales»; ese 40 % es el máximo recomendado de endeudamiento total, e incluye las cuotas de todas las
deudas (hipoteca, préstamo del coche, estudios, compras a plazos y tarjetas).
https://clientebancario.bde.es/pcb/es/menu-horizontal/podemosayudarte/consultasreclama/consultasreclama/

    ratio = (cuotas mensuales de todas las deudas) / (ingresos netos mensuales) · 100
"""

LIMITE_BDE = 40.0


def detalle(ingresos, hipoteca=0, prestamos=0, tarjetas=0):
    if not (ingresos > 0 and hipoteca >= 0 and prestamos >= 0 and tarjetas >= 0):
        raise ValueError("entrada fuera de rango")
    deuda = hipoteca + prestamos + tarjetas
    ratio = deuda / ingresos * 100
    return {"ratio": ratio, "cuotas_totales": float(deuda), "libre": ingresos - deuda,
            "libre_pct": 100 - ratio, "limite_bde": LIMITE_BDE,
            "margen_hasta_limite": ingresos * LIMITE_BDE / 100 - deuda, "supera_limite": deuda * 100 > LIMITE_BDE * ingresos}


def calcular(ingresos, hipoteca=0, prestamos=0, tarjetas=0):
    """Ratio de endeudamiento en %."""
    return detalle(ingresos, hipoteca, prestamos, tarjetas)["ratio"]
