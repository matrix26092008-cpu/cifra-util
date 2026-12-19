"""Meses necesarios para llegar a una cantidad ahorrando una cuota mensual con interés compuesto.

Fuente: Plan de Educación Financiera (CNMV y Banco de España), Finanzas para Todos, actividad «Cálculo de ahorro e intereses»
(https://www.finanzasparatodos.es/programa-educacion-financiera/actividades/calculo_ahorro_intereses.pdf): interés compuesto
Cf = C0 (1 + r/n)^(n·t), con n las veces al año que se capitalizan los intereses. Aquí n = 12 (capitalización mensual,
i = rentabilidad anual / 12) y la cuota se ingresa al final de cada mes (misma convención que ahorro_objetivo):
    capital(m) = C0 · (1 + i)^m + A · ((1 + i)^m − 1) / i      (si i = 0: C0 + A · m)
Resultado: el primer mes m en que capital(m) ≥ objetivo (0 si C0 ya lo alcanza). Se calcula mes a mes (capital × (1 + i) + A)
con un máximo de 100 años; si no llega en ese plazo, ValueError("inalcanzable"). La rentabilidad no está garantizada.
"""
MAX_MESES = 1200


def _validar(objetivo, capital_actual, aportacion_mensual, rentabilidad):
    def num(x):
        return isinstance(x, (int, float)) and not isinstance(x, bool) and x == x
    if not (num(objetivo) and 0 < objetivo <= 1e10):
        raise ValueError("objetivo")
    if not (num(capital_actual) and 0 <= capital_actual <= 1e10):
        raise ValueError("capital_actual")
    if not (num(aportacion_mensual) and 0 <= aportacion_mensual <= 1e10):
        raise ValueError("aportacion_mensual")
    if not (num(rentabilidad) and -50 <= rentabilidad <= 100):
        raise ValueError("rentabilidad")


def detalle(objetivo, capital_actual, aportacion_mensual, rentabilidad):
    _validar(objetivo, capital_actual, aportacion_mensual, rentabilidad)
    i = rentabilidad / 100 / 12
    cap, meses, serie = float(capital_actual), 0, [float(capital_actual)]
    while cap < objetivo - 1e-9 and meses < MAX_MESES:
        cap = cap * (1 + i) + aportacion_mensual
        meses += 1
        serie.append(cap)
    if cap < objetivo - 1e-9:
        raise ValueError("inalcanzable")
    aportado = capital_actual + aportacion_mensual * meses
    tabla = []
    for k in range(1, (meses + 11) // 12 + 1):
        m = min(12 * k, meses)
        tabla.append({"anio": k, "aportado": capital_actual + aportacion_mensual * m, "capital": serie[m]})
    return {"meses": meses, "anios_completos": meses // 12, "meses_sueltos": meses % 12, "total_aportado": aportado,
            "intereses": cap - aportado, "capital_final": cap, "ya_alcanzado": meses == 0, "tabla": tabla}


def calcular(objetivo, capital_actual, aportacion_mensual, rentabilidad):
    """Meses necesarios."""
    return detalle(objetivo, capital_actual, aportacion_mensual, rentabilidad)["meses"]
