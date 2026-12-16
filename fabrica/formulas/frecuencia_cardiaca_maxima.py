"""Frecuencia cardiaca máxima estimada (Tanaka) y pulsaciones objetivo por reserva cardiaca (Karvonen).

Tanaka H, Monahan KD, Seals DR (2001). Age-predicted maximal heart rate revisited. J Am Coll Cardiol 37(1):153-156.
https://doi.org/10.1016/S0735-1097(00)01054-8   FCmáx = 208 − 0,7 · edad (adultos sanos).
Karvonen MJ, Kentala E, Mustala O (1957). The effects of training on heart rate; a longitudinal study.
Ann Med Exp Biol Fenn 35(3):307-315 (PMID 13470504).   objetivo = reposo + p · (FCmáx − reposo).
"""
INTENSIDADES = (50, 60, 70, 80, 90)


def detalle(edad, fc_reposo):
    if not (edad == int(edad) and 18 <= edad <= 90 and 30 <= fc_reposo <= 120):
        raise ValueError("entrada fuera de rango")
    fcmax = 208 - 0.7 * edad
    if not fc_reposo < fcmax:
        raise ValueError("el pulso en reposo debe ser menor que la FCmáx")
    reserva = fcmax - fc_reposo
    d = {"fcmax": fcmax, "reserva": reserva}
    for p in INTENSIDADES:
        d["p%d" % p] = fc_reposo + p / 100 * reserva
    return d


def calcular(edad, fc_reposo):
    """FCmáx en pulsaciones por minuto."""
    return detalle(edad, fc_reposo)["fcmax"]
