"""Varianza y desviación típica (poblacional y muestral) de una lista de datos.

  media x̄ = Σx/n; suma de cuadrados SC = Σ(x − x̄)²
  poblacional: σ² = SC/n;  σ = √σ²
  muestral:    s² = SC/(n − 1);  s = √s²
Fuentes: INE, «Manual básico de Estadística», cap. 8 (varianza y desviación típica con divisor n) y nota sobre la
cuasivarianza (divisor n − 1); NIST/SEMATECH e-Handbook, 1.3.5.6 «Measures of Scale» (divisor N − 1).
Entrada: lista de 2 a 500 números finitos y «tipo» («poblacional» o «muestral», el número principal).
La misma lógica está en fabrica/calculadoras/desviacion_tipica/puro.js.
"""
import math

MAX_DATOS = 500
MAX_ABS = 1e9
_TIPOS = ("poblacional", "muestral")


def detalle(datos, tipo="muestral"):
    if tipo not in _TIPOS:
        raise ValueError("tipo")
    if not isinstance(datos, (list, tuple)) or not 2 <= len(datos) <= MAX_DATOS:
        raise ValueError("datos")
    for x in datos:
        if isinstance(x, bool) or not isinstance(x, (int, float)) or not math.isfinite(x) or abs(x) > MAX_ABS:
            raise ValueError("datos")
    n = len(datos)
    media = math.fsum(datos) / n
    sc = math.fsum((x - media) * (x - media) for x in datos)
    vp = sc / n
    vm = sc / (n - 1)
    dp = math.sqrt(vp)
    dm = math.sqrt(vm)
    return {"resultado": dp if tipo == "poblacional" else dm, "n": n, "media": media, "suma_cuadrados": sc,
            "varianza_poblacional": vp, "desviacion_poblacional": dp, "varianza_muestral": vm, "desviacion_muestral": dm,
            "minimo": float(min(datos)), "maximo": float(max(datos))}


def calcular(datos, tipo="muestral"):
    """Desviación típica del tipo elegido."""
    return detalle(datos, tipo)["resultado"]
