"""Tabla de frecuencias de una lista de datos: absolutas, relativas y acumuladas.

  frecuencia absoluta  f_i = veces que aparece cada valor
  frecuencia relativa  h_i = f_i / n            (porcentaje = 100·h_i)
  acumulada            F_i = f_1 + … + f_i ;  H_i = F_i / n
Los números se ordenan de menor a mayor; las categorías (texto) quedan en el orden en que aparecen.
Número principal: la frecuencia absoluta más alta.
Entrada: lista de 1 a 500 datos (todos números o todos texto), con un máximo de 40 valores distintos.
La misma lógica está en fabrica/calculadoras/tabla_frecuencias/puro.js.
"""
import math

MAX_DATOS, MAX_DISTINTOS, MAX_ABS, MAX_TEXTO = 500, 40, 1e12, 30


def detalle(datos):
    if not isinstance(datos, (list, tuple)) or not 1 <= len(datos) <= MAX_DATOS:
        raise ValueError("datos")
    texto = isinstance(datos[0], str)
    for x in datos:
        if texto:
            if not isinstance(x, str) or not 1 <= len(x) <= MAX_TEXTO:
                raise ValueError("datos")
        elif isinstance(x, bool) or not isinstance(x, (int, float)) or not math.isfinite(x) or abs(x) > MAX_ABS:
            raise ValueError("datos")
    frec = {}
    for x in datos:
        frec[x] = frec.get(x, 0) + 1
    if len(frec) > MAX_DISTINTOS:
        raise ValueError("distintos")
    valores = list(frec) if texto else sorted(frec)
    n = len(datos)
    absolutas = [frec[v] for v in valores]
    acumuladas, total = [], 0
    for f in absolutas:
        total += f
        acumuladas.append(total)
    fmax = max(absolutas)
    return {"resultado": fmax, "n": n, "distintos": len(valores), "frecuencia_max": fmax, "relativa_max": fmax / n,
            "porcentaje_max": 100 * fmax / n, "categorico": texto, "valores": valores, "absolutas": absolutas,
            "relativas": [f / n for f in absolutas], "acumuladas": acumuladas,
            "relativas_acumuladas": [f / n for f in acumuladas]}


def calcular(datos):
    """Frecuencia absoluta más alta."""
    return detalle(datos)["resultado"]
