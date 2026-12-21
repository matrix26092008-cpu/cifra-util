"""Crecimiento de un fondo (p. ej. indexado) con aportaciones mensuales, descontando la inflación.

Fuente: Banco de España, «Tipos de interés nominales y reales» (preguntas frecuentes de política monetaria):
«El tipo de interés real se define como el tipo de interés nominal menos la inflación» y el ejemplo: con un 5 % nominal
y un 2 % de inflación, el ahorrador necesita 102 euros para comprar lo que antes costaba 100.
https://www.bde.es/wbe/es/areas-actuacion/politica-monetaria/preguntas-frecuentes/papel-tipos-interes/tipos-de-interes-nominales-y-reales.html

Modelo (hipótesis del usuario, nada de datos de mercado):
    i = (1 + r)^(1/12) − 1                      rentabilidad nominal anual efectiva r, pasada a mensual
    capital final = C0·(1+i)^N + A·((1+i)^N − 1)/i     (N = 12·años; aportación A al final de cada mes; si i = 0, C0 + A·N)
    valor en euros de hoy = capital final / (1 + π)^años    (π = inflación anual: lo que antes costaba 100 € cuesta 100·(1+π))
    tipo real aproximado (definición del Banco de España) = r − π; tipo real exacto = (1+r)/(1+π) − 1.
La rentabilidad no está garantizada.
"""


def _num(x):
    return not isinstance(x, bool) and isinstance(x, (int, float)) and x == x


def _validar(capital_inicial, aportacion, rentabilidad, inflacion, anios):
    if not (_num(capital_inicial) and 0 <= capital_inicial <= 1e10):
        raise ValueError("capital_inicial")
    if not (_num(aportacion) and 0 <= aportacion <= 1e9):
        raise ValueError("aportacion")
    if not (_num(rentabilidad) and -50 <= rentabilidad <= 100):
        raise ValueError("rentabilidad")
    if not (_num(inflacion) and -10 <= inflacion <= 50):
        raise ValueError("inflacion")
    if not (_num(anios) and 1 <= anios <= 60 and anios == int(anios)):
        raise ValueError("anios")


def _capital(c0, a, r, meses):
    i = (1 + r / 100) ** (1 / 12) - 1
    if i == 0:
        return c0 + a * meses
    f = (1 + i) ** meses
    return c0 * f + a * (f - 1) / i


def detalle(capital_inicial, aportacion, rentabilidad, inflacion, anios):
    _validar(capital_inicial, aportacion, rentabilidad, inflacion, anios)
    anios = int(anios)
    deflactor = (1 + inflacion / 100) ** anios
    final = _capital(capital_inicial, aportacion, rentabilidad, 12 * anios)
    aportado = capital_inicial + aportacion * 12 * anios
    tabla = []
    for k in range(1, anios + 1):
        c = _capital(capital_inicial, aportacion, rentabilidad, 12 * k)
        tabla.append({"anio": k, "aportado": capital_inicial + aportacion * 12 * k, "nominal": c,
                      "real": c / (1 + inflacion / 100) ** k})
    return {
        "valor_real": final / deflactor,
        "capital_final": final,
        "total_aportado": aportado,
        "perdida_inflacion": final - final / deflactor,
        "tipo_real_bde": rentabilidad - inflacion,
        "tipo_real_exacto": ((1 + rentabilidad / 100) / (1 + inflacion / 100) - 1) * 100,
        "tabla": tabla,
    }


def calcular(capital_inicial, aportacion, rentabilidad, inflacion, anios):
    """Valor del capital final en euros de hoy (poder adquisitivo)."""
    return detalle(capital_inicial, aportacion, rentabilidad, inflacion, anios)["valor_real"]
