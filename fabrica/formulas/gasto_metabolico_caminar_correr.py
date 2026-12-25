"""Gasto energético al caminar o correr con las ecuaciones metabólicas del ACSM.

VO2 (ml/kg/min), v en m/min y g = pendiente en tanto por uno:
  caminar: 0,1·v + 1,8·v·g + 3,5   (menos de 3,7 mph ≈ 6 km/h)
  correr:  0,2·v + 0,9·v·g + 3,5   (más de 5 mph ≈ 8 km/h)
Peterman JE et al. (2022), https://doi.org/10.1016/j.ijcrp.2022.200154 (ecuaciones, intervalos, estado estable, MET = VO2/3,5).
kcal = MET × peso × horas: Herrmann SD et al. (2024), https://doi.org/10.1016/j.jshs.2023.10.010
"""
KM_POR_MILLA = 1.609344
KG_POR_LIBRA = 0.45359237
LIMITES = {"caminar": (1.0, 6.0, 0.1, 1.8), "correr": (8.0, 20.0, 0.2, 0.9)}


def detalle(modo, velocidad, pendiente, peso, minutos, sistema="metrico"):
    if modo not in LIMITES or sistema not in ("metrico", "imperial"):
        raise ValueError("modo o sistema no válido")
    imp = sistema == "imperial"
    kmh = velocidad * KM_POR_MILLA if imp else velocidad
    kg = peso * KG_POR_LIBRA if imp else peso
    vmin, vmax, a, b = LIMITES[modo]
    if not (vmin <= kmh <= vmax and 0 <= pendiente <= 15 and 20 <= kg <= 300 and 1 <= minutos <= 600):
        raise ValueError("entrada fuera de rango")
    v = kmh * 1000 / 60
    vo2 = a * v + b * v * pendiente / 100 + 3.5
    met = vo2 / 3.5
    return {"kcal": met * kg * minutos / 60, "vo2": vo2, "met": met, "kcal_hora": met * kg, "velocidad_kmh": kmh}


def calcular(modo, velocidad, pendiente, peso, minutos, sistema="metrico"):
    """Kilocalorías totales (incluido el gasto en reposo)."""
    return detalle(modo, velocidad, pendiente, peso, minutos, sistema)["kcal"]
