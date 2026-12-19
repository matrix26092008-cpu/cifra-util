"""Puntos IPF GL (relativos al peso corporal) de powerlifting.

Fuente oficial (International Powerlifting Federation): «The IPF GL Coefficients for Relative Scoring» (mayo de 2020),
https://www.powerlifting.sport/fileadmin/ipf/data/ipf-formula/IPF_GL_Coefficients-2020.pdf
  coeficiente = 100 / (A − B · e^(−C · peso_corporal)), redondeado a 6 decimales; puntos = coeficiente · resultado.
"""
from math import exp

# (A, B, C) de la Tabla 1 del documento de la IPF
COEF = {
    ("hombre", "equipado", "completa"): (1236.25115, 1449.21864, 0.01644),
    ("hombre", "clasico", "completa"): (1199.72839, 1025.18162, 0.00921),
    ("hombre", "equipado", "banca"): (381.22073, 733.79378, 0.02398),
    ("hombre", "clasico", "banca"): (320.98041, 281.40258, 0.01008),
    ("mujer", "equipado", "completa"): (758.63878, 949.31382, 0.02435),
    ("mujer", "clasico", "completa"): (610.32796, 1045.59282, 0.03048),
    ("mujer", "equipado", "banca"): (221.82209, 357.00377, 0.02937),
    ("mujer", "clasico", "banca"): (142.40398, 442.52671, 0.04724),
}


def detalle(total, peso_corporal, sexo, equipo, prueba):
    if (sexo, equipo, prueba) not in COEF:
        raise ValueError("modalidad no válida")
    if not (0 < total <= 1500):
        raise ValueError("total fuera de rango")
    if not (40 <= peso_corporal <= 200):
        raise ValueError("peso corporal fuera de rango")
    a, b, c = COEF[(sexo, equipo, prueba)]
    den = a - b * exp(-c * peso_corporal)
    if den <= 0:
        raise ValueError("peso corporal fuera de rango")
    coef = round(100 / den, 6)
    return {"coeficiente": coef, "puntos": round(coef * total, 6), "total_para_100": 100 / coef}


def calcular(total, peso_corporal, sexo, equipo, prueba):
    """Puntos IPF GL."""
    return detalle(total, peso_corporal, sexo, equipo, prueba)["puntos"]
