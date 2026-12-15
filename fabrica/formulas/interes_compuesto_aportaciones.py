"""Capital final de una inversión con interés compuesto mensual y aportaciones mensuales (al final de cada mes).

Fuente: Plan de Educación Financiera (CNMV, Banco de España y Ministerio de Asuntos Económicos y Transformación
Digital), «El poder del interés compuesto: así crece tu dinero», Finanzas para Todos.
https://www.finanzasparatodos.es/el-poder-del-interes-compuesto-asi-crece-tu-dinero

    C_final = C0 · (1 + r/m)^(m·t) + A · ((1 + r/m)^(m·t) − 1) / (r/m)      con m = 12 (aportación mensual)
    (si r = 0, C_final = C0 + A · m · t). r es la rentabilidad anual SUPUESTA, no garantizada.
"""


def _capital(c0, a, r, meses):
    i = r / 100 / 12
    if i == 0:
        return c0 + a * meses
    f = (1 + i) ** meses
    return c0 * f + a * (f - 1) / i


def detalle(capital_inicial, aportacion_mensual, rentabilidad, anios):
    if not (capital_inicial >= 0 and aportacion_mensual >= 0 and -50 <= rentabilidad <= 100 and 1 <= anios <= 80
            and anios == int(anios)):
        raise ValueError("entrada fuera de rango")
    anios = int(anios)
    final = _capital(capital_inicial, aportacion_mensual, rentabilidad, anios * 12)
    aportado = capital_inicial + aportacion_mensual * 12 * anios
    tabla = [{"anio": k, "aportado": capital_inicial + aportacion_mensual * 12 * k,
              "capital": _capital(capital_inicial, aportacion_mensual, rentabilidad, k * 12)} for k in range(1, anios + 1)]
    return {"capital_final": final, "total_aportado": aportado, "intereses": final - aportado, "tabla": tabla}


def calcular(capital_inicial, aportacion_mensual, rentabilidad, anios):
    """Capital final en euros."""
    return detalle(capital_inicial, aportacion_mensual, rentabilidad, anios)["capital_final"]
