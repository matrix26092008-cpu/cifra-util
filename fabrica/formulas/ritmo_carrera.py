"""Ritmo, velocidad y predicción de tiempo en otra distancia (fórmula de Riegel).

Ritmo = tiempo / distancia; velocidad = distancia / tiempo (definiciones).
Predicción: T2 = T1 · (D2 / D1)^1,06 (Riegel PS, 1981, «Athletic records and human endurance», American Scientist
69(3):285-290, PMID 7235349; el exponente 1,06 figura en Blythe y Király (2016), PLoS ONE 11(6):e0157257,
https://doi.org/10.1371/journal.pone.0157257). Válida de forma aproximada entre unos 1.500 m y el maratón.
"""
EXPONENTE = 1.06
KM_POR_MILLA = 1.609344   # definición internacional de la milla
DISTANCIAS = (("5 km", 5.0), ("10 km", 10.0), ("media", 21.0975), ("maratón", 42.195))


def _tiempo_s(horas, minutos, segundos):
    if not (0 <= horas <= 99 and 0 <= minutos < 60 and 0 <= segundos < 60):
        raise ValueError("tiempo fuera de rango")
    t = horas * 3600 + minutos * 60 + segundos
    if not t > 0:
        raise ValueError("el tiempo debe ser mayor que 0")
    return t


def detalle(distancia_km=None, horas=0, minutos=0, segundos=0, distancia_objetivo_km=None,
            distancia_mi=None, distancia_objetivo_mi=None):
    """Distancias en km, o en millas si se dan `distancia_mi` y `distancia_objetivo_mi` (se convierten con 1 mi = 1,609344 km)."""
    if distancia_mi is not None:
        distancia_km = distancia_mi * KM_POR_MILLA
    if distancia_objetivo_mi is not None:
        distancia_objetivo_km = distancia_objetivo_mi * KM_POR_MILLA
    if distancia_km is None or distancia_objetivo_km is None:
        raise ValueError("falta una distancia")
    if not (0.1 <= distancia_km <= 200 and 0.1 <= distancia_objetivo_km <= 200):
        raise ValueError("distancia fuera de rango")
    t1 = _tiempo_s(horas, minutos, segundos)
    t2 = t1 * (distancia_objetivo_km / distancia_km) ** EXPONENTE
    tabla = []
    for nombre, d in DISTANCIAS:
        t = t1 * (d / distancia_km) ** EXPONENTE
        tabla.append({"nombre": nombre, "km": d, "tiempo_s": t, "ritmo_s_km": t / d, "ritmo_s_mi": t / d * KM_POR_MILLA})
    return {"tiempo_s": t1, "ritmo_s_km": t1 / distancia_km, "velocidad_kmh": distancia_km / (t1 / 3600),
            "pred_tiempo_s": t2, "pred_tiempo_min": t2 / 60, "pred_ritmo_s_km": t2 / distancia_objetivo_km,
            "pred_velocidad_kmh": distancia_objetivo_km / (t2 / 3600), "tabla": tabla,
            "ritmo_s_mi": t1 / distancia_km * KM_POR_MILLA, "velocidad_mph": distancia_km / (t1 / 3600) / KM_POR_MILLA,
            "pred_ritmo_s_mi": t2 / distancia_objetivo_km * KM_POR_MILLA,
            "pred_velocidad_mph": distancia_objetivo_km / (t2 / 3600) / KM_POR_MILLA}


def calcular(distancia_km=None, horas=0, minutos=0, segundos=0, distancia_objetivo_km=None,
             distancia_mi=None, distancia_objetivo_mi=None):
    """Tiempo previsto en la distancia objetivo, en minutos."""
    return detalle(distancia_km, horas, minutos, segundos, distancia_objetivo_km,
                   distancia_mi, distancia_objetivo_mi)["pred_tiempo_min"]
