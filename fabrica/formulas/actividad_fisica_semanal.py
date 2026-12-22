"""Actividad física semanal en minutos equivalentes de intensidad moderada (adultos).

Fuentes oficiales (abiertas el 22/12/2026):
  Ministerio de Sanidad (2023), «Las personas adultas deben realizar actividad física con regularidad»:
    150-300 min moderados o 75-150 vigorosos o combinación; 1 min vigoroso ≈ 2 moderados; fuerza ≥ 2 días.
  HHS, Physical Activity Guidelines for Americans, 2.ª ed.: la misma regla 1 = 2; más de 300 min = muy activo.
Categoría: 0 menos de 150 min equivalentes; 1 de 150 a 300; 2 más de 300.
"""


def detalle(moderado, vigoroso, fuerza):
    if not 0 <= moderado <= 5000:
        raise ValueError("moderado fuera de rango")
    if not 0 <= vigoroso <= 3000:
        raise ValueError("vigoroso fuera de rango")
    if not (0 <= fuerza <= 7 and fuerza == int(fuerza)):
        raise ValueError("días de fuerza no válidos")
    eq = moderado + 2 * vigoroso
    return {"equivalentes": eq, "porcentaje": eq / 150 * 100, "faltan": max(0, 150 - eq),
            "categoria": 0 if eq < 150 else 1 if eq <= 300 else 2, "cumple_fuerza": 1 if fuerza >= 2 else 0}


def calcular(moderado, vigoroso, fuerza):
    """Minutos equivalentes de intensidad moderada a la semana."""
    return detalle(moderado, vigoroso, fuerza)["equivalentes"]
