"""Categoría de peso y de edad de la IPF para un lifter.

Fuente oficial: IPF Technical Rulebook (vigente desde el 1 de marzo de 2026), apartados 1.1 (categorías de edad) y 1.2
(categorías de peso corporal).
https://www.powerlifting.sport/fileadmin/ipf/data/rules/technical-rules/english/2026_IPF_Technical_Rulebook__effective_01_March_2026__v3.pdf
Edad = año de la competición − año de nacimiento (la IPF usa la edad que se cumple en el año natural).
"""
LIMITES = {
    "hombre": (59, 66, 74, 83, 93, 105, 120),   # y 120+ (sin límite)
    "mujer": (47, 52, 57, 63, 69, 76, 84),      # y 84+ (sin límite)
}
EXTRA_JOVEN = {"hombre": 53, "mujer": 43}      # categoría solo para subjúnior y júnior


def _edad_cat(edad):
    if edad <= 18:
        return "subjunior"
    if edad <= 23:
        return "junior"
    if edad <= 39:
        return "open"
    if edad <= 49:
        return "master1"
    if edad <= 59:
        return "master2"
    if edad <= 69:
        return "master3"
    return "master4"


def detalle(peso_corporal, sexo, anio_nacimiento, anio_competicion):
    if sexo not in LIMITES:
        raise ValueError("sexo no válido")
    if not (30 <= peso_corporal <= 250):
        raise ValueError("peso fuera de rango")
    if anio_nacimiento != int(anio_nacimiento) or anio_competicion != int(anio_competicion):
        raise ValueError("año no válido")
    edad = int(anio_competicion - anio_nacimiento)
    if not (14 <= edad <= 100):
        raise ValueError("edad fuera de rango")
    cat = _edad_cat(edad)
    w = round(peso_corporal * 100)
    lims = list(LIMITES[sexo])
    if cat in ("subjunior", "junior"):
        lims = [EXTRA_JOVEN[sexo]] + lims
    anterior = None
    for lim in lims:
        if w <= lim * 100:
            return {"clase": lim, "mas": False, "limite_superior": lim, "limite_inferior": anterior,
                    "margen": round(lim - w / 100, 2),
                    "bajar_para_inferior": None if anterior is None else round(w / 100 - anterior, 2),
                    "edad": edad, "categoria_edad": cat, "tambien_open": edad >= 19}
        anterior = lim
    return {"clase": lims[-1], "mas": True, "limite_superior": None, "limite_inferior": anterior, "margen": None,
            "bajar_para_inferior": round(w / 100 - anterior, 2), "edad": edad, "categoria_edad": cat,
            "tambien_open": edad >= 19}


def calcular(peso_corporal, sexo, anio_nacimiento, anio_competicion):
    """Categoría de peso (kg nominales; en las «+» es el límite de la anterior)."""
    return detalle(peso_corporal, sexo, anio_nacimiento, anio_competicion)["clase"]
