"""Intereses BRUTOS de un depósito a plazo fijo (antes de impuestos y retenciones), según TAE o TIN y plazo en meses.

Fuente: Banco de España, Portal del Cliente Bancario, «TAE de un depósito o producto de ahorro»:
https://clientebancario.bde.es/pcb/es/menu-horizontal/podemosayudarte/tiposinteres/guia_textual/latae/tae_deposito.html
La TAE está basada en el interés compuesto y en la hipótesis de que los intereses obtenidos se reinvierten al mismo tipo;
el TIN es el tipo aplicado sobre el importe durante el plazo (Finanzas para Todos, «TIN y TAE ¿qué son y por qué debo conocerlos?»).

  Con TAE:  intereses = C · ((1 + TAE)^(meses/12) − 1)           (interés compuesto durante meses/12 años)
  Con TIN:  intereses = C · TIN · meses/12                        (intereses cobrados al vencimiento, sin reinvertir)
  TAE equivalente (con TIN, sin gastos) = (1 + TIN · meses/12)^(12/meses) − 1
Sin impuestos, retenciones, comisiones ni gastos: el resultado es antes de impuestos.
"""


def _validar(capital, tipo, clase, plazo_meses):
    if not (isinstance(capital, (int, float)) and 0 < capital <= 1e9):
        raise ValueError("capital")
    if not (isinstance(tipo, (int, float)) and 0 <= tipo <= 100):
        raise ValueError("tipo")
    if clase not in ("tae", "tin"):
        raise ValueError("clase")
    if not (isinstance(plazo_meses, (int, float)) and 1 <= plazo_meses <= 120 and plazo_meses == int(plazo_meses)):
        raise ValueError("plazo_meses")


def _intereses(capital, tipo, clase, meses):
    if clase == "tae":
        return capital * ((1 + tipo / 100) ** (meses / 12) - 1)
    return capital * tipo / 100 * meses / 12


def detalle(capital, tipo, clase, plazo_meses):
    _validar(capital, tipo, clase, plazo_meses)
    m = int(plazo_meses)
    i = _intereses(capital, tipo, clase, m)
    if clase == "tae":
        tae = tipo
    else:
        tae = ((1 + tipo / 100 * m / 12) ** (12 / m) - 1) * 100
    tabla = [{"mes": k, "intereses": _intereses(capital, tipo, clase, k)} for k in range(1, m + 1)]
    return {"intereses_brutos": i, "total_bruto": capital + i, "rentabilidad_total": i / capital * 100,
            "tae_equivalente": tae, "tabla": tabla}


def calcular(capital, tipo, clase, plazo_meses):
    """Intereses brutos (€) al vencimiento."""
    return detalle(capital, tipo, clase, plazo_meses)["intereses_brutos"]
