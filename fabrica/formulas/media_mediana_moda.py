"""Media aritmética, mediana y moda de una lista de valores.

Fuente: INE, Julio Casado, «Manual básico de Estadística», cap. 8 «Medidas descriptivas de una variable estadística»
(https://www.ine.es/ine/oposiciones/temario_2021/manual_basico_estadistica.pdf):
  - Media aritmética: suma de los valores de todas las unidades dividida por el número de unidades (x̄ = Σx / n).
  - Mediana: con los valores ordenados, si n es impar es el valor central (posición (n+1)/2); si n es par, la media de los
    dos centrales (posiciones n/2 y n/2 + 1). Ejemplos del manual: (5, 5, 6, 8, 8, 10, 10) → 8; (5, 5, 6, 8, 8, 10) → 7.
  - Moda: el valor más frecuente. Si varios valores empatan en la frecuencia máxima, se devuelven todos (el manual no fija
    otra regla); si ninguno se repite, la lista incluye todos los valores y `sin_repetidos` es verdadero.
Entrada: lista de 1 a 500 números finitos. La misma lógica está en fabrica/calculadoras/media_mediana_moda/puro.js.
"""
import math

MAX_DATOS = 500
MAX_ABS = 1e12


def detalle(datos):
    if not isinstance(datos, (list, tuple)) or not 1 <= len(datos) <= MAX_DATOS:
        raise ValueError("datos")
    for x in datos:
        if isinstance(x, bool) or not isinstance(x, (int, float)) or not math.isfinite(x) or abs(x) > MAX_ABS:
            raise ValueError("datos")
    orden = sorted(datos)
    n = len(orden)
    media = math.fsum(orden) / n
    mediana = orden[n // 2] if n % 2 else (orden[n // 2 - 1] + orden[n // 2]) / 2
    frec = {}
    for x in orden:
        frec[x] = frec.get(x, 0) + 1
    fmax = max(frec.values())
    modas = sorted(v for v, f in frec.items() if f == fmax)
    return {"n": n, "suma": math.fsum(orden), "media": media, "mediana": mediana, "modas": modas, "num_modas": len(modas), "moda_menor": modas[0],
            "frecuencia_moda": fmax, "sin_repetidos": fmax == 1 and n > 1, "minimo": orden[0], "maximo": orden[-1],
            "rango": orden[-1] - orden[0]}


def calcular(datos):
    """Media aritmética; mediana y moda van en detalle()."""
    return detalle(datos)["media"]
