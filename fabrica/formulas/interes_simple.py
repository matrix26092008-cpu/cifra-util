"""Interés simple: los intereses se calculan siempre sobre el capital inicial y no se suman al capital.

Fuentes oficiales (abiertas y leídas el 19/12/2026):
  Banco de España, Portal del Cliente Bancario, «Cuestiones generales» (tipos de interés):
  «En operaciones a interés simple, los intereses no se suman al capital.» Ejemplo: préstamo de 1.000 €,
  capital devuelto a los dos años, 3 % anual: «Los intereses se liquidan al final de cada año, 30 euros cada año.»
  https://clientebancario.bde.es/pcb/es/menu-horizontal/podemosayudarte/tiposinteres/guia_textual/cuestionesgenerales/
  Finanzas para Todos (CNMV y Banco de España), «Interés simple e interés compuesto»: los intereses se calculan «solo
  sobre el capital invertido al inicio», por lo que «el interés que se obtiene en cada periodo es siempre el mismo»
  (ejemplo: 1.000 € al 5 % anual dan 50 € cada año).
  https://www.finanzasparatodos.es/interes-simple-e-interes-compuesto-sabes-que-es-cada-uno

    interés de cada año = C · r / 100 (siempre el mismo);  interés total = C · r / 100 · n;  capital final = C + interés total
con C el capital, r el tipo nominal anual en % y n los años completos. La misma lógica está en
fabrica/calculadoras/interes_simple/puro.js.
"""


def detalle(capital, tipo, anios):
    if isinstance(capital, bool) or not isinstance(capital, (int, float)) or not 0 < capital <= 50_000_000:
        raise ValueError("capital")
    if isinstance(tipo, bool) or not isinstance(tipo, (int, float)) or not 0 <= tipo <= 100:
        raise ValueError("tipo")
    if isinstance(anios, bool) or not isinstance(anios, (int, float)) or anios != int(anios) or not 1 <= anios <= 50:
        raise ValueError("anios")
    n = int(anios)
    anual = capital * tipo / 100
    return {"interes_anual": anual, "interes_total": anual * n, "capital_final": capital + anual * n,
            "anual": [{"anio": k, "interes_acum": anual * k, "saldo": capital + anual * k} for k in range(1, n + 1)]}


def calcular(capital, tipo, anios):
    """Interés total (€) tras `anios` años completos a interés simple."""
    return detalle(capital, tipo, anios)["interes_total"]
