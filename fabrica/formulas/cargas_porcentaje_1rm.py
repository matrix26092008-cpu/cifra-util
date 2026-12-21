"""Cargas de trabajo según el porcentaje de tu 1RM y repeticiones estimadas con ese porcentaje.

Mismas fórmulas y fuentes que repeticion_maxima_1rm, despejadas (publicaciones, no organismo oficial):
  Epley B. (1985). Poundage Chart. Boyd Epley Workout. Lincoln, Nebraska.   1RM = w · (1 + r/30)  =>  r = 30 · (1RM/w − 1)
  Brzycki M. (1993). Strength testing: predicting a one-rep max from reps-to-fatigue. Journal of Physical Education,
  Recreation & Dance 64(1):88-90. https://doi.org/10.1080/07303084.1993.10606684   1RM = w · 36 / (37 − r)  =>  r = 37 − 36 · w/1RM
Con w = 1RM · p/100. Las fórmulas solo valen hasta 10 repeticiones, es decir, desde el 75 % del 1RM (ambas dan exactamente 10);
por debajo no se estiman repeticiones. Al 100 % son 1 repetición por definición de 1RM.
"""
PORCENTAJES = (100, 95, 90, 85, 80, 75, 70, 65, 60, 55, 50)


def _reps(p):
    """(epley, brzycki, media) de repeticiones al p % del 1RM; None fuera del rango de validez (p < 75)."""
    if p == 100:
        return 1.0, 1.0, 1.0
    if p < 75:
        return None, None, None
    ep = 30 * (100 / p - 1)
    br = 37 - 36 * p / 100
    return ep, br, (ep + br) / 2


def _redondear(x, paso):
    return x if paso == 0 else int(x / paso + 0.5) * paso


def detalle(rm, porcentaje, redondeo=0):
    if not (rm > 0 and porcentaje == int(porcentaje) and 40 <= porcentaje <= 100 and redondeo >= 0):
        raise ValueError("entrada fuera de rango")
    ep, br, me = _reps(porcentaje)
    tabla = []
    for p in PORCENTAJES:
        e, b, m = _reps(p)
        tabla.append({"pct": p, "peso": _redondear(rm * p / 100, redondeo), "reps_epley": e, "reps_brzycki": b, "reps": m})
    return {"peso": _redondear(rm * porcentaje / 100, redondeo), "peso_exacto": rm * porcentaje / 100,
            "reps_epley": ep, "reps_brzycki": br, "reps": me, "tabla": tabla}


def calcular(rm, porcentaje, redondeo=0):
    """Carga (en las unidades del 1RM) al porcentaje elegido, redondeada al múltiplo `redondeo` (0 = sin redondear)."""
    return detalle(rm, porcentaje, redondeo)["peso"]
