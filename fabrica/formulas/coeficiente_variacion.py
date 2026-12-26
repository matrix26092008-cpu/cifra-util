"""Media, desviación típica y coeficiente de variación de dos conjuntos de datos, para comparar su dispersión.

  media x̄ = Σx/n ; SC = Σ(x − x̄)²
  poblacional: σ = √(SC/n) ; muestral: s = √(SC/(n − 1))
  CV = desviación / x̄ · 100 (en %)
Datos no negativos (escala de razón) y media mayor que 0. «mas_disperso»: 1 = A, 2 = B, 0 = igual.
La misma lógica está en fabrica/calculadoras/coeficiente_variacion/puro.js.
"""
import math

MAX_DATOS = 500
MAX_VALOR = 1e9
_TIPOS = ("poblacional", "muestral")


def _resumen(datos, tipo, nombre):
    if not isinstance(datos, (list, tuple)) or not 2 <= len(datos) <= MAX_DATOS:
        raise ValueError(nombre)
    for x in datos:
        if isinstance(x, bool) or not isinstance(x, (int, float)) or not math.isfinite(x) or not 0 <= x <= MAX_VALOR:
            raise ValueError(nombre)
    n = len(datos)
    media = math.fsum(datos) / n
    if not media > 0:
        raise ValueError(nombre)
    sc = math.fsum((x - media) * (x - media) for x in datos)
    desv = math.sqrt(sc / (n if tipo == "poblacional" else n - 1))
    return n, media, desv, 100 * desv / media


def detalle(datos_a, datos_b, tipo="poblacional"):
    if tipo not in _TIPOS:
        raise ValueError("tipo")
    na, ma, da, cva = _resumen(datos_a, tipo, "datos_a")
    nb, mb, db, cvb = _resumen(datos_b, tipo, "datos_b")
    if abs(cva - cvb) <= 1e-9 * max(cva, cvb, 1.0):
        mas = 0
    else:
        mas = 1 if cva > cvb else 2
    return {"resultado": cva, "n_a": na, "media_a": ma, "desviacion_a": da, "cv_a": cva,
            "n_b": nb, "media_b": mb, "desviacion_b": db, "cv_b": cvb, "mas_disperso": mas}


def calcular(datos_a, datos_b, tipo="poblacional"):
    """Coeficiente de variación del conjunto A, en %."""
    return detalle(datos_a, datos_b, tipo)["resultado"]
