"""Índice de calor (sensación térmica por calor) con la regresión de Rothfusz y los ajustes del NWS/NOAA.

Fuente oficial: NOAA / National Weather Service, Weather Prediction Center, «The Heat Index Equation»
https://www.wpc.ncep.noaa.gov/html/heatindex_equation.shtml
  HI = -42.379 + 2.04901523·T + 10.14333127·RH - 0.22475541·T·RH - 0.00683783·T² - 0.05481717·RH²
       + 0.00122874·T²·RH + 0.00085282·T·RH² - 0.00000199·T²·RH²        (T en °F, RH en %)
  Ajuste restado si RH < 13 % y 80 °F ≤ T ≤ 112 °F:  ((13 - RH)/4) · √((17 - |T - 95|)/17)
  Ajuste sumado si RH > 85 % y 80 °F ≤ T ≤ 87 °F:    ((RH - 85)/10) · ((87 - T)/5)
  Primero se calcula la fórmula simple HI = 0,5·(T + 61 + (T - 68)·1,2 + 0,094·RH); si la media de ese valor y T
  es de 80 °F o más, se aplica la regresión completa con sus ajustes.
Entrada: temperatura (°C) o temperatura_f (°F), humedad (% de humedad relativa). El resultado va en la unidad de la entrada.
"""
import math

F_MIN, F_MAX = 68.0, 122.0   # 20 a 50 °C


def _a_f(entrada):
    t, tf = entrada.get("temperatura"), entrada.get("temperatura_f")
    if (t is None) == (tf is None):
        raise ValueError("temperatura")
    if tf is None:
        return float(t) * 1.8 + 32, "c"
    return float(tf), "f"


def _hi_f(t, rh):
    simple = 0.5 * (t + 61.0 + (t - 68.0) * 1.2 + rh * 0.094)
    if (simple + t) / 2 < 80:
        return simple, "simple", 0.0
    hi = (-42.379 + 2.04901523 * t + 10.14333127 * rh - 0.22475541 * t * rh - 0.00683783 * t * t
          - 0.05481717 * rh * rh + 0.00122874 * t * t * rh + 0.00085282 * t * rh * rh
          - 0.00000199 * t * t * rh * rh)
    aj = 0.0
    if rh < 13 and 80 <= t <= 112:
        aj = -((13 - rh) / 4) * math.sqrt((17 - abs(t - 95.0)) / 17)
    elif rh > 85 and 80 <= t <= 87:
        aj = ((rh - 85) / 10) * ((87 - t) / 5)
    return hi + aj, "regresion", aj


def detalle(**entrada):
    tf, u = _a_f(entrada)
    rh = entrada.get("humedad")
    if not (isinstance(tf, float) and F_MIN - 1e-9 <= tf <= F_MAX + 1e-9):
        raise ValueError("temperatura")
    if rh is None or not (0 <= float(rh) <= 100):
        raise ValueError("humedad")
    rh = float(rh)
    hi, metodo, aj = _hi_f(tf, rh)
    f2c = lambda x: (x - 32) / 1.8  # noqa: E731
    res = {"sensacion_f": hi, "sensacion_c": f2c(hi), "temperatura_c": f2c(tf), "temperatura_f": tf,
           "metodo": metodo, "ajuste_f": aj, "aplica_tabla": 80 <= tf <= 110 and rh >= 40}
    res["sensacion"] = res["sensacion_c"] if u == "c" else hi
    res["diferencia"] = (res["sensacion_c"] - res["temperatura_c"]) if u == "c" else hi - tf
    return res


def calcular(**entrada):
    """Índice de calor en la unidad de la temperatura de entrada (°C o °F)."""
    return detalle(**entrada)["sensacion"]
