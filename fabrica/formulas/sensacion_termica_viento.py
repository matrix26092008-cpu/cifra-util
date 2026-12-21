"""Sensación térmica por viento (wind chill) con la fórmula del NWS.

Fuente oficial: NOAA / National Weather Service, «Wind Chill Calculator» y su FAQ
https://www.weather.gov/epz/wxcalc_rh   y   https://www.weather.gov/media/epz/wxcalc/windChill.pdf
  Wind chill (°F) = 35.74 + 0.6215·T - 35.75·V^0.16 + 0.4275·T·V^0.16     (T en °F, V en mph)
  Definida solo para T ≤ 50 °F y viento > 3 mph.
Entrada: temperatura (°C) o temperatura_f (°F); viento (km/h) o viento_mph. El resultado va en la unidad de la temperatura.
La conversión usa °F = 1,8·°C + 32 y 1 mph = 1,609344 km/h.
"""
KMH_MPH = 1.609344
F_MIN, F_MAX = -58.0, 50.0          # -50 a 10 °C
V_MIN_MPH, V_MAX_MPH = 3.0, 100.0   # el viento debe superar 3 mph


def detalle(**entrada):
    t, tf = entrada.get("temperatura"), entrada.get("temperatura_f")
    if (t is None) == (tf is None):
        raise ValueError("temperatura")
    u = "c" if tf is None else "f"
    tf = float(t) * 1.8 + 32 if tf is None else float(tf)
    v, vm = entrada.get("viento"), entrada.get("viento_mph")
    if (v is None) == (vm is None):
        raise ValueError("viento")
    vm = float(v) / KMH_MPH if vm is None else float(vm)
    if not (F_MIN - 1e-9 <= tf <= F_MAX + 1e-9):
        raise ValueError("temperatura")
    if not (V_MIN_MPH < vm <= V_MAX_MPH + 1e-9):
        raise ValueError("viento")
    p = vm ** 0.16
    wc = 35.74 + 0.6215 * tf - 35.75 * p + 0.4275 * tf * p
    f2c = lambda x: (x - 32) / 1.8  # noqa: E731
    res = {"sensacion_f": wc, "sensacion_c": f2c(wc), "temperatura_c": f2c(tf), "temperatura_f": tf,
           "viento_mph": vm, "viento_kmh": vm * KMH_MPH}
    res["sensacion"] = res["sensacion_c"] if u == "c" else wc
    res["diferencia"] = (res["sensacion_c"] - res["temperatura_c"]) if u == "c" else wc - tf
    return res


def calcular(**entrada):
    """Sensación térmica por viento en la unidad de la temperatura de entrada (°C o °F)."""
    return detalle(**entrada)["sensacion"]
