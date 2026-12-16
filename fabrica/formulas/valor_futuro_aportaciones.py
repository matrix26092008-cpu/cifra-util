"""Valor futuro de un capital con aportaciones periódicas (anuales, semestrales, trimestrales o mensuales).

Fuentes: Plan de Educación Financiera (CNMV, Banco de España y Ministerio de Economía), Finanzas para Todos, actividad
«Cálculo de ahorro e intereses»: interés compuesto  Cf = C0 · (1 + r/n)^(n·t)  (n = veces al año que se capitalizan los
intereses); y calculadora de interés compuesto de Investor.gov (SEC), que admite aportación periódica y capitalización anual,
semestral, trimestral o mensual.
https://www.finanzasparatodos.es/programa-educacion-financiera/actividades/calculo_ahorro_intereses.pdf

Aquí la capitalización coincide con la periodicidad de la aportación: m periodos al año, i = r/(100·m), N = m·años.
Cada aportación A que lleva k periodos invertida vale A·(1+i)^k (la fórmula de la fuente aplicada a ella); sumando la serie
geométrica:
    final  = C0·(1+i)^N + A·((1+i)^N − 1)/i               (aportación al final de cada periodo)
    inicio = lo anterior · (1+i) en la parte de aportaciones (cada aportación gana un periodo más)
Si i = 0: C0 + A·N. La rentabilidad es una hipótesis, no está garantizada.
"""
FRECUENCIAS = (1, 2, 4, 12)
MOMENTOS = ("final", "inicio")


def _validar(capital_inicial, aportacion, rentabilidad, anios, frecuencia, momento):
    def num(x):
        return not isinstance(x, bool) and isinstance(x, (int, float)) and x == x
    if not (num(capital_inicial) and 0 <= capital_inicial <= 1e10):
        raise ValueError("capital_inicial")
    if not (num(aportacion) and 0 <= aportacion <= 1e9):
        raise ValueError("aportacion")
    if not (num(rentabilidad) and -50 <= rentabilidad <= 100):
        raise ValueError("rentabilidad")
    if not (num(anios) and 1 <= anios <= 60 and anios == int(anios)):
        raise ValueError("anios")
    if not (num(frecuencia) and frecuencia in FRECUENCIAS):
        raise ValueError("frecuencia")
    if momento not in MOMENTOS:
        raise ValueError("momento")


def _capital(c0, a, i, n, momento):
    if i == 0:
        return c0 + a * n
    f = (1 + i) ** n
    anualidad = a * (f - 1) / i
    if momento == "inicio":
        anualidad *= 1 + i
    return c0 * f + anualidad


def detalle(capital_inicial, aportacion, rentabilidad, anios, frecuencia=12, momento="final"):
    _validar(capital_inicial, aportacion, rentabilidad, anios, frecuencia, momento)
    m, anios = int(frecuencia), int(anios)
    i = rentabilidad / 100 / m
    final = _capital(capital_inicial, aportacion, i, m * anios, momento)
    aportado = capital_inicial + aportacion * m * anios
    tabla = [{"anio": k, "aportado": capital_inicial + aportacion * m * k,
              "capital": _capital(capital_inicial, aportacion, i, m * k, momento)} for k in range(1, anios + 1)]
    return {"capital_final": final, "total_aportado": aportado, "intereses": final - aportado, "tabla": tabla}


def calcular(capital_inicial, aportacion, rentabilidad, anios, frecuencia=12, momento="final"):
    """Capital final en euros."""
    return detalle(capital_inicial, aportacion, rentabilidad, anios, frecuencia, momento)["capital_final"]
