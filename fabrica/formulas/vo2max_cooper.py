"""VO2máx estimado con el test de los 12 minutos (Cooper).

Cooper KH (1968). A means of assessing maximal oxygen intake. JAMA 203(3):201-204. https://doi.org/10.1001/jama.1968.03140030033008
Forma métrica de la ecuación (distancia en metros): VO2máx = (d − 504,9) / 44,73, tal como la recogen
Mackała et al. (2019) https://doi.org/10.3390/ijerph17010234 y Soleimani et al. (2021) https://doi.org/10.1002/fsn3.2319
"""
M_POR_MILLA = 1609.344


def detalle(distancia_m=None, distancia_mi=None):
    d = distancia_mi * M_POR_MILLA if distancia_mi is not None else distancia_m
    if d is None or not 600 <= d <= 4500:
        raise ValueError("distancia fuera de rango")
    vo2 = (d - 504.9) / 44.73
    return {"vo2max": vo2, "met": vo2 / 3.5, "distancia_m": d, "velocidad_kmh": d / 200}


def calcular(distancia_m=None, distancia_mi=None):
    """VO2máx estimado en ml/kg/min."""
    return detalle(distancia_m, distancia_mi)["vo2max"]
