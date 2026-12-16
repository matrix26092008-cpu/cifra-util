"""Variación porcentual, porcentaje que es una parte de un total, y aplicar un porcentaje a una cantidad.

Fuente: Instituto Nacional de Estadística (INE), «Manual básico de estadística», capítulo 6 «Trabajar con porcentajes»
(https://www.ine.es/ine/oposiciones/temario_2021/manual_basico_estadistica.pdf): si una variable pasa del valor B al valor A,
«el cambio absoluto es A−B y el cambio porcentual es (A−B)/B × 100, en donde B es la base del porcentaje»; la proporción de una
cantidad respecto a un total del que forma parte es parte/total × 100.

    variación %   = (final − inicial) / inicial · 100          (inicial > 0)
    proporción %  = parte / total · 100                        (total > 0)
    aplicar p %   = valor · (1 + p/100)    (despeje de la variación)
    p % de total  = total · p / 100        (despeje de la proporción; es la regla de tres directa)
Modos: «variacion», «proporcion», «aplicar» y «parte». La misma lógica está en fabrica/calculadoras/porcentaje_variacion/puro.js.
"""
LIM = 1e12


def _n(x, campo, minimo, maximo=LIM, estricto_min=False):
    if isinstance(x, bool) or not isinstance(x, (int, float)) or x != x:
        raise ValueError(campo)
    if (x <= minimo if estricto_min else x < minimo) or x > maximo:
        raise ValueError(campo)
    return x


def detalle(modo, valor_inicial=None, valor_final=None, parte=None, total=None, valor=None, porcentaje=None):
    if modo == "variacion":
        b, a = _n(valor_inicial, "valor_inicial", 0, estricto_min=True), _n(valor_final, "valor_final", 0)
        return {"modo": modo, "resultado": (a - b) / b * 100, "diferencia": a - b, "factor": a / b}
    if modo == "proporcion":
        p, t = _n(parte, "parte", 0), _n(total, "total", 0, estricto_min=True)
        return {"modo": modo, "resultado": p / t * 100, "diferencia": t - p, "factor": p / t}
    if modo == "aplicar":
        v, p = _n(valor, "valor", 0), _n(porcentaje, "porcentaje", -100, 1e6)
        return {"modo": modo, "resultado": v * (1 + p / 100), "diferencia": v * p / 100, "factor": 1 + p / 100}
    if modo == "parte":
        t, p = _n(total, "total", 0), _n(porcentaje, "porcentaje", -1e6, 1e6)
        return {"modo": modo, "resultado": t * p / 100, "diferencia": t - t * p / 100, "factor": p / 100}
    raise ValueError("modo")


def calcular(modo, valor_inicial=None, valor_final=None, parte=None, total=None, valor=None, porcentaje=None):
    """Número principal del modo elegido: % de variación, % de proporción, cantidad resultante o parte."""
    return detalle(modo, valor_inicial, valor_final, parte, total, valor, porcentaje)["resultado"]
