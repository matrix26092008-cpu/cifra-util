"""Cuartiles (Q1, mediana, Q3) y rango intercuartílico (Q3 − Q1) de una lista de datos.

No hay un único método de cuartiles (E. Langford, «Quartiles in Elementary Statistics», Journal of Statistics
Education 14(3), 2006, doi:10.1080/10691898.2006.11910589). Se ofrecen tres, con los datos ordenados:
  mitades: Q1 y Q3 son las medianas de la mitad inferior y superior, sin contar la mediana si n es impar
           (Moore y McCabe; glosario de los California Common Core State Standards).
  nmas1:   posición p·(n+1) con interpolación lineal (NIST/SEMATECH e-Handbook, 7.2.6.2).
  cdf:     si n·p es entero, media de los valores n·p y n·p+1; si no, el valor de posición redondeada
           hacia arriba (Langford, método 4).
Entrada: lista de 4 a 500 números finitos y «metodo».
La misma lógica está en fabrica/calculadoras/cuartiles_rango_intercuartilico/puro.js.
"""
import math

MAX_DATOS = 500
MAX_ABS = 1e9
_METODOS = ("mitades", "nmas1", "cdf")


def _mediana(v):
    n = len(v)
    return v[n // 2] if n % 2 else (v[n // 2 - 1] + v[n // 2]) / 2


def _cuartil(v, p, metodo):
    n = len(v)
    if metodo == "mitades":
        return _mediana(v[: n // 2] if p < 0.5 else v[(n + 1) // 2:])
    if metodo == "nmas1":
        h = p * (n + 1)
        k = int(math.floor(h))
        if k < 1:
            return v[0]
        if k >= n:
            return v[-1]
        return v[k - 1] + (h - k) * (v[k] - v[k - 1])
    h = p * n
    if h == math.floor(h):
        k = int(h)
        return (v[k - 1] + v[k]) / 2
    return v[int(math.ceil(h)) - 1]


def detalle(datos, metodo="cdf"):
    if metodo not in _METODOS:
        raise ValueError("metodo")
    if not isinstance(datos, (list, tuple)) or not 4 <= len(datos) <= MAX_DATOS:
        raise ValueError("datos")
    for x in datos:
        if isinstance(x, bool) or not isinstance(x, (int, float)) or not math.isfinite(x) or abs(x) > MAX_ABS:
            raise ValueError("datos")
    v = sorted(float(x) for x in datos)
    q1, q3 = _cuartil(v, 0.25, metodo), _cuartil(v, 0.75, metodo)
    return {"resultado": q3 - q1, "ric": q3 - q1, "q1": q1, "mediana": _mediana(v), "q3": q3,
            "n": len(v), "minimo": v[0], "maximo": v[-1]}


def calcular(datos, metodo="cdf"):
    """Rango intercuartílico."""
    return detalle(datos, metodo)["resultado"]
