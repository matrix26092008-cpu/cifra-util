"""Tiempo de viaje según distancia y velocidad media, o velocidad media según distancia y tiempo, con paradas de descanso.

velocidad = distancia / tiempo;  tiempo = distancia / velocidad (definiciones).
Paradas: recomendación de la Dirección General de Tráfico (revista DGT, «7 consejos para evitar la fatiga», 2015, y «Siete consejos
para evitar la fatiga», 2014): «Durante el viaje, pare y descanse cada 2 horas o cada 200 kilómetros y aproveche para estirar las piernas».
Se aplica lo que ocurra antes: cada tramo conduciendo dura como máximo 2 h o 200 km. Con t horas conduciendo y d km, el número de
tramos es ceil(max(t/2, d/200)) y las paradas son tramos − 1 (no se cuenta parada al llegar). Es la recomendación para un solo
conductor; la duración de cada parada la elige quien usa la calculadora.
El mismo cálculo está en fabrica/calculadoras/velocidad_media_viaje/puro.js.
"""
import math

MODOS = ("tiempo", "velocidad")
EPS = 1e-9


def detalle(modo, distancia_km, velocidad_kmh=None, horas=0, minutos=0, minutos_parada=0):
    if modo not in MODOS:
        raise ValueError("modo")
    if not (0 < distancia_km <= 20000):
        raise ValueError("distancia_km")
    if not (0 <= minutos_parada <= 240):
        raise ValueError("minutos_parada")
    if modo == "tiempo":
        if velocidad_kmh is None or not (1 <= velocidad_kmh <= 300):
            raise ValueError("velocidad_kmh")
        t_h = distancia_km / velocidad_kmh
        v = float(velocidad_kmh)
    else:
        if not (0 <= horas <= 999 and 0 <= minutos < 60):
            raise ValueError("tiempo")
        t_h = horas + minutos / 60
        if not t_h > 0:
            raise ValueError("tiempo")
        v = distancia_km / t_h
        if not (1 <= v <= 300):
            raise ValueError("velocidad_kmh")
    tramos = max(1, math.ceil(max(t_h / 2, distancia_km / 200) - EPS))
    paradas = tramos - 1
    t_min = t_h * 60
    return {"tiempo_min": t_min, "velocidad_kmh": v, "paradas": float(paradas), "tramos": float(tramos),
            "tiempo_paradas_min": paradas * minutos_parada, "tiempo_total_min": t_min + paradas * minutos_parada,
            "tramo_min": t_min / tramos, "tramo_km": distancia_km / tramos}


def calcular(modo, distancia_km, velocidad_kmh=None, horas=0, minutos=0, minutos_parada=0):
    """Minutos de conducción (modo «tiempo») o velocidad media en km/h (modo «velocidad»)."""
    d = detalle(modo, distancia_km, velocidad_kmh, horas, minutos, minutos_parada)
    return d["tiempo_min"] if modo == "tiempo" else d["velocidad_kmh"]
