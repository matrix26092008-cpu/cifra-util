"""Estimación de la repetición máxima (1RM) a partir de un peso y las repeticiones hechas.

Fuentes (publicaciones, no organismo oficial):
  Epley B. (1985). Poundage Chart. Boyd Epley Workout. Lincoln, Nebraska.   1RM = w · (1 + r/30)
  Brzycki M. (1993). Strength testing: predicting a one-rep max from reps-to-fatigue. Journal of Physical Education,
  Recreation & Dance 64(1):88-90. https://doi.org/10.1080/07303084.1993.10606684   1RM = w · 36 / (37 − r)
Válidas de forma aproximada para r ≤ 10. Resultado: media de ambas.
"""
PORCENTAJES = (100, 95, 90, 85, 80, 75, 70, 65, 60, 55, 50)


def detalle(peso, repeticiones):
    if not (peso > 0 and repeticiones == int(repeticiones) and 1 <= repeticiones <= 10):
        raise ValueError("entrada fuera de rango")
    epley = peso * (1 + repeticiones / 30)
    brzycki = peso * 36 / (37 - repeticiones)
    media = (epley + brzycki) / 2
    return {"epley": epley, "brzycki": brzycki, "media": media,
            "tabla": [{"pct": p, "peso": media * p / 100} for p in PORCENTAJES]}


def calcular(peso, repeticiones):
    """1RM estimado (media de Epley y Brzycki), en las unidades del peso."""
    return detalle(peso, repeticiones)["media"]
