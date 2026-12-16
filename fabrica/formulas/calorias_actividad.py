"""Calorías gastadas en una actividad: kcal = MET × peso (kg) × horas.

Fuente (publicación científica, no organismo oficial): Herrmann SD, Willis EA, Ainsworth BE, et al. «2024 Adult Compendium of
Physical Activities: A third update of the energy costs of human activities». Journal of Sport and Health Science 2024;13(1):6-12,
https://doi.org/10.1016/j.jshs.2023.10.010. Los valores MET y los códigos de actividad se han comprobado en las tablas publicadas
en https://pacompendium.com/ (comprobado el 2026-12-16). Conversión del propio Compendium: 1 MET = 1 kcal/kg/h
(https://pacompendium.com/unite-conversions/).
Solo se incluyen actividades cuyo MET figura con respaldo bibliográfico en el Compendium (se han excluido las marcadas como
«estimadas» por los autores). Resultado = gasto total (incluye el gasto en reposo), para un adulto; es una media poblacional.
El mismo cálculo está en fabrica/calculadoras/calorias_actividad/puro.js.
"""
ACTIVIDADES = (  # (grupo, código del Compendium, MET)
    ("caminar", "17152", 2.8),
    ("caminar", "17190", 3.8),
    ("caminar", "17200", 4.8),
    ("caminar", "17220", 5.5),
    ("caminar", "17080", 6.0),
    ("correr", "12028", 6.5),
    ("correr", "12030", 8.5),
    ("correr", "12050", 9.3),
    ("correr", "12070", 11.0),
    ("correr", "12090", 12.0),
    ("correr", "12020", 7.5),
    ("bici", "01010", 4.0),
    ("bici", "01020", 6.8),
    ("bici", "01030", 8.0),
    ("bici", "01040", 10.0),
    ("bici", "01200", 6.8),
    ("agua", "18240", 5.8),
    ("agua", "18230", 9.8),
    ("agua", "18310", 6.0),
    ("agua", "18265", 5.3),
    ("gimnasio", "02150", 2.3),
    ("gimnasio", "02105", 2.8),
    ("gimnasio", "02054", 3.5),
    ("gimnasio", "02050", 6.0),
    ("gimnasio", "02035", 5.0),
    ("gimnasio", "02048", 5.0),
    ("gimnasio", "02000", 7.3),
    ("gimnasio", "02022", 3.8),
    ("baile", "03090", 4.8),
    ("baile", "03033", 5.0),
    ("baile", "03042", 6.0),
    ("deporte", "15610", 7.0),
    ("deporte", "15605", 9.5),
    ("deporte", "15675", 6.8),
    ("deporte", "15690", 8.0),
    ("deporte", "15685", 4.5),
    ("deporte", "15055", 7.5),
    ("deporte", "15030", 5.5),
    ("deporte", "15660", 4.0),
    ("deporte", "15720", 3.0),
    ("deporte", "15265", 4.3),
    ("hogar", "05043", 3.0),
    ("hogar", "05030", 3.3),
    ("hogar", "05049", 3.5),
    ("hogar", "08066", 2.0),
    ("hogar", "08095", 5.5),
)
MET = {c: m for _, c, m in ACTIVIDADES}


LB_A_KG = 0.45359237  # definición exacta de la libra avoirdupois (NIST SP 811 / Handbook 44), para las variantes en libras


def detalle(actividad, peso_kg=None, minutos=None, peso_lb=None):
    """El peso se da en kg (peso_kg) o, en las variantes de EE. UU., en libras (peso_lb)."""
    actividad = str(actividad)
    if actividad not in MET:
        raise ValueError("actividad")
    if peso_kg is None:
        if peso_lb is None:
            raise ValueError("peso_kg")
        peso_kg = peso_lb * LB_A_KG
    if minutos is None:
        raise ValueError("minutos")
    if not (20 <= peso_kg <= 300):
        raise ValueError("peso_kg")
    if not (1 <= minutos <= 1440):
        raise ValueError("minutos")
    met = MET[actividad]
    horas = minutos / 60
    kcal = met * peso_kg * horas
    return {"kcal": kcal, "met": met, "kcal_hora": met * peso_kg, "horas": horas}


def calcular(actividad, peso_kg=None, minutos=None, peso_lb=None):
    """Kilocalorías gastadas."""
    return detalle(actividad, peso_kg, minutos, peso_lb)["kcal"]
