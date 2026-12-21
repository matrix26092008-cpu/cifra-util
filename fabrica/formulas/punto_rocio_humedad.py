"""Punto de rocío y humedad relativa con la fórmula de Magnus-Tetens que publica el NWS/NOAA.

Fuente oficial: NOAA / National Weather Service, «Vapor Pressure» y «Wet-bulb Temperature and Dewpoint Temperature
from Air Temperature and Relative Humidity» (calculadoras meteorológicas del NWS)
https://www.weather.gov/media/epz/wxcalc/vaporPressure.pdf  y  https://www.weather.gov/media/epz/wxcalc/wetBulbTdFromRh.pdf
  es = 6.11 · 10^(7.5·T / (237.3 + T))      presión de vapor de saturación (hPa), T en °C
  e  = es(Td)   (presión de vapor real a partir del punto de rocío)   ;   HR = e / es · 100
  Td = 237.3 · ln(e/6.11) / (7.5·ln 10 − ln(e/6.11))   con e = es · HR / 100
Entrada: temperatura (°C) o temperatura_f (°F) y UNA de: humedad (%, devuelve el punto de rocío) o rocio / rocio_f
(punto de rocío, devuelve la humedad relativa). El punto de rocío va en la unidad de la temperatura de entrada.
"""
import math

T_MIN_F, T_MAX_F = -40.0, 122.0   # -40 a 50 °C
TD_MIN_C = -60.0


def es(t_c):
    return 6.11 * 10 ** (7.5 * t_c / (237.3 + t_c))


def detalle(**entrada):
    t, tf = entrada.get("temperatura"), entrada.get("temperatura_f")
    if (t is None) == (tf is None):
        raise ValueError("temperatura")
    u = "c" if tf is None else "f"
    tc = float(t) if tf is None else (float(tf) - 32) / 1.8
    if not (T_MIN_F - 1e-9 <= tc * 1.8 + 32 <= T_MAX_F + 1e-9):
        raise ValueError("temperatura")
    hr = entrada.get("humedad")
    r, rf = entrada.get("rocio"), entrada.get("rocio_f")
    if hr is not None and (r is not None or rf is not None):
        raise ValueError("humedad")
    est = es(tc)
    if hr is not None:
        hr = float(hr)
        if not (1 <= hr <= 100):
            raise ValueError("humedad")
        e = est * hr / 100
        x = math.log(e / 6.11)
        td = 237.3 * x / (7.5 * math.log(10) - x)
        modo = "rocio"
    else:
        if (r is None) == (rf is None):
            raise ValueError("rocio")
        td = float(r) if rf is None else (float(rf) - 32) / 1.8
        if not (TD_MIN_C - 1e-9 <= td <= tc + 1e-9):
            raise ValueError("rocio")
        e = es(td)
        hr = e / est * 100
        modo = "humedad"
    res = {"rocio_c": td, "rocio_f": td * 1.8 + 32, "humedad": hr, "temperatura_c": tc, "temperatura_f": tc * 1.8 + 32,
           "presion_saturacion": est, "presion_vapor": e, "depresion": (tc - td) if u == "c" else (tc - td) * 1.8,
           "modo": modo}
    res["rocio"] = res["rocio_c"] if u == "c" else res["rocio_f"]
    res["principal"] = res["rocio"] if modo == "rocio" else hr
    return res


def calcular(**entrada):
    """Punto de rocío (en la unidad de la temperatura) si se da la humedad; humedad relativa (%) si se da el rocío."""
    return detalle(**entrada)["principal"]
