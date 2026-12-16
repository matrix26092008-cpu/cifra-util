"""Proteína diaria de referencia para adultos (EFSA): PRI = 0,83 g/kg de peso y día; AR = 0,66 g/kg y día.

Fuente oficial: EFSA (2017), «Dietary Reference Values for nutrients. Summary report», tabla 3 (ARs y PRIs de proteína),
https://www.efsa.europa.eu/sites/default/files/2017_09_DRVs_summary_report.pdf (abierto y comprobado el 2026-12-16;
basado en EFSA Journal 2012;10(2):2557, https://doi.org/10.2903/j.efsa.2012.2557).
Adultos desde 18 años: AR 0,66 y PRI 0,83 g/kg/día (proteína de calidad PD-CAAS 1,0, dieta mixta europea).
Suplemento sobre el valor de una mujer no embarazada ni lactante (PRI / AR, g/día): embarazo 1.er trimestre +1 / +0,52;
2.º +9 / +7,2; 3.º +28 / +23; lactancia 0-6 meses +19 / +15; más de 6 meses +13 / +10.
La EFSA no fija valores distintos para deportistas. Mismo cálculo en fabrica/calculadoras/proteina_diaria/puro.js.
"""
AR_KG = 0.66
PRI_KG = 0.83
SITUACIONES = {  # situación: (extra PRI g/día, extra AR g/día)
    "ninguna": (0, 0),
    "embarazo_1": (1, 0.52),
    "embarazo_2": (9, 7.2),
    "embarazo_3": (28, 23),
    "lactancia_0_6": (19, 15),
    "lactancia_6_mas": (13, 10),
}


def detalle(peso_kg, situacion="ninguna"):
    if situacion not in SITUACIONES:
        raise ValueError("situacion")
    if not (30 <= peso_kg <= 300):
        raise ValueError("peso_kg")
    ep, ea = SITUACIONES[situacion]
    return {"pri_g": PRI_KG * peso_kg + ep, "ar_g": AR_KG * peso_kg + ea, "extra_pri_g": ep, "pri_g_kg": (PRI_KG * peso_kg + ep) / peso_kg}


def calcular(peso_kg, situacion="ninguna"):
    """Proteína de referencia (PRI) en g/día."""
    return detalle(peso_kg, situacion)["pri_g"]
