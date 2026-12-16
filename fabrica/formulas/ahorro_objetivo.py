"""Cuánto ahorrar al mes para llegar a una cantidad en N años con una rentabilidad anual supuesta.

Fuente: Plan de Educación Financiera (CNMV y Banco de España), Finanzas para Todos, «Calculadora ahorrar para un objetivo»
(https://www.finanzasparatodos.es/herramientas/calculadora-ahorrar-para-un-objetivo) y «El poder del interés compuesto».
Fórmula de anualidad (aportación al final de cada mes, capitalización mensual i = r/12, n = 12·años):
    objetivo = C0 · (1 + i)^n + A · ((1 + i)^n − 1) / i     =>     A = (objetivo − C0 · (1 + i)^n) · i / ((1 + i)^n − 1)
Si i = 0: A = (objetivo − C0) / n. Si el capital actual ya llega al objetivo, A = 0. La rentabilidad no está garantizada.
"""


def _validar(objetivo, capital_actual, rentabilidad, anios):
    if not (isinstance(objetivo, (int, float)) and 0 < objetivo <= 1e10):
        raise ValueError("objetivo")
    if not (isinstance(capital_actual, (int, float)) and 0 <= capital_actual <= 1e10):
        raise ValueError("capital_actual")
    if not (isinstance(rentabilidad, (int, float)) and -50 <= rentabilidad <= 100):
        raise ValueError("rentabilidad")
    if not (isinstance(anios, (int, float)) and 1 <= anios <= 60 and anios == int(anios)):
        raise ValueError("anios")


def _capital(c0, a, i, meses):
    if i == 0:
        return c0 + a * meses
    f = (1 + i) ** meses
    return c0 * f + a * (f - 1) / i


def detalle(objetivo, capital_actual, rentabilidad, anios):
    _validar(objetivo, capital_actual, rentabilidad, anios)
    n = int(anios) * 12
    i = rentabilidad / 100 / 12
    f = (1 + i) ** n
    if i == 0:
        a = (objetivo - capital_actual) / n
    else:
        a = (objetivo - capital_actual * f) * i / (f - 1)
    a = max(0.0, a)
    final = _capital(capital_actual, a, i, n)
    aportado = capital_actual + a * n
    tabla = [{"anio": k, "aportado": capital_actual + a * 12 * k, "capital": _capital(capital_actual, a, i, 12 * k)}
             for k in range(1, int(anios) + 1)]
    return {"aportacion_mensual": a, "total_aportado": aportado, "intereses": final - aportado, "capital_final": final,
            "ya_alcanzado": a == 0, "tabla": tabla}


def calcular(objetivo, capital_actual, rentabilidad, anios):
    """Aportación mensual (€) necesaria."""
    return detalle(objetivo, capital_actual, rentabilidad, anios)["aportacion_mensual"]
