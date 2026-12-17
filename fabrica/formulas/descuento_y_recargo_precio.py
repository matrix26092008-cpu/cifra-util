"""Precio final tras descuentos y recargos sucesivos (hasta 4 ajustes), sin impuestos.

Fuente oficial: INE, «Manual básico de estadística», capítulo 6 «Trabajar con porcentajes», apartados 5 y 9:
https://www.ine.es/ine/oposiciones/temario_2021/manual_basico_estadistica.pdf
 - si una variable pasa de B a A, el cambio porcentual es (A−B)/B × 100, donde B es la base del porcentaje;
 - «un error que se comete con cierta frecuencia es el de sumar porcentajes»: la variación acumulada se obtiene convirtiendo cada
   porcentaje en índice de variación (en tanto por uno) y multiplicando (1,127 × 1,176 × 1,171 × 0,973 = 1,505).

    precio tras el paso i = precio tras el paso i−1 · (1 + s_i · p_i / 100),   s_i = −1 (descuento) o +1 (recargo)
    variación total % = (precio final / precio inicial − 1) · 100
Cada porcentaje tiene como base el precio resultante del paso anterior. No se calculan impuestos.
"""
TIPOS = ("descuento", "recargo")
MAX_PASOS = 4


def _num(x):
    return not isinstance(x, bool) and isinstance(x, (int, float)) and x == x


def detalle(precio_inicial, tipo_1="descuento", porcentaje_1=None, tipo_2="descuento", porcentaje_2=None,
            tipo_3="descuento", porcentaje_3=None, tipo_4="descuento", porcentaje_4=None):
    """Los pasos con porcentaje None se omiten; hace falta al menos uno."""
    if not (_num(precio_inicial) and 0 < precio_inicial <= 1e9):
        raise ValueError("precio_inicial")
    entradas = [(1, tipo_1, porcentaje_1), (2, tipo_2, porcentaje_2), (3, tipo_3, porcentaje_3), (4, tipo_4, porcentaje_4)]
    precio = float(precio_inicial)
    suma = 0.0
    pasos = []
    for i, t, p in entradas:
        if p is None:
            continue
        if t not in TIPOS:
            raise ValueError("tipo_%d" % i)
        if not (_num(p) and 0 <= p <= (100 if t == "descuento" else 1000)):
            raise ValueError("porcentaje_%d" % i)
        antes = precio
        signo = -1 if t == "descuento" else 1
        precio = antes * (1 + signo * p / 100)
        suma += signo * p
        pasos.append({"paso": i, "tipo": t, "porcentaje": p, "base": antes, "importe": precio - antes, "precio": precio})
    if not pasos:
        raise ValueError("porcentaje_1")
    return {"precio_final": precio, "diferencia": precio - precio_inicial, "variacion_pct": (precio / precio_inicial - 1) * 100,
            "suma_porcentajes": suma, "precio_si_se_suman": precio_inicial * (1 + suma / 100), "pasos": pasos}


def calcular(precio_inicial, tipo_1="descuento", porcentaje_1=None, tipo_2="descuento", porcentaje_2=None,
             tipo_3="descuento", porcentaje_3=None, tipo_4="descuento", porcentaje_4=None):
    """Precio final."""
    return detalle(precio_inicial, tipo_1, porcentaje_1, tipo_2, porcentaje_2, tipo_3, porcentaje_3, tipo_4, porcentaje_4)["precio_final"]
