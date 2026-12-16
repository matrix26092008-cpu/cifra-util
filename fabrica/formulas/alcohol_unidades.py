"""Unidades de Bebida Estándar (UBE) de una bebida alcohólica y comparación con los límites de bajo riesgo del Ministerio de Sanidad.

Fuente oficial: Ministerio de Sanidad, «Límites de Consumo de Bajo Riesgo de Alcohol. Actualización del riesgo relacionado con los
niveles de consumo de alcohol, el patrón de consumo y el tipo de bebida» (2020). En España 1 UBE = 10 g de alcohol puro; límites de
consumo promedio de bajo riesgo: 20 g/día (2 UBE) en hombres y 10 g/día (1 UBE) en mujeres; consumo intensivo (binge drinking):
60 g o más (6 UBE) en hombres y 40 g o más (4 UBE) en mujeres en una sesión. «No existe un nivel de consumo seguro de alcohol.»
Gramos de alcohol puro = volumen de la bebida × graduación (% vol) / 100 × densidad del etanol. Densidad del etanol: 0,7893 g/cm³ a
20 °C (PubChem, NIH/NLM, registro HSDB), redondeada a 0,789 g/ml.
El mismo cálculo está en fabrica/calculadoras/alcohol_unidades/puro.js.
"""
GRAMOS_UBE = 10.0
DENSIDAD_ETANOL = 0.789  # g/ml
LIMITE_DIA_G = {"hombre": 20.0, "mujer": 10.0}
EPISODIO_G = {"hombre": 60.0, "mujer": 40.0}


def detalle(volumen_ml, graduacion, bebidas, sexo):
    if sexo not in LIMITE_DIA_G:
        raise ValueError("sexo")
    if not (0 < volumen_ml <= 5000):
        raise ValueError("volumen_ml")
    if not (0 < graduacion <= 96):
        raise ValueError("graduacion")
    if not (0 < bebidas <= 100):
        raise ValueError("bebidas")
    etanol_ml = volumen_ml * graduacion / 100
    gramos_bebida = etanol_ml * DENSIDAD_ETANOL
    gramos = gramos_bebida * bebidas
    limite = LIMITE_DIA_G[sexo]
    episodio = EPISODIO_G[sexo]
    return {
        "ube": gramos / GRAMOS_UBE,
        "ube_bebida": gramos_bebida / GRAMOS_UBE,
        "gramos": gramos,
        "gramos_bebida": gramos_bebida,
        "etanol_ml": etanol_ml * bebidas,
        "limite_g": limite,
        "limite_ube": limite / GRAMOS_UBE,
        "pct_limite": gramos / limite * 100,
        "supera_limite": gramos > limite,
        "episodio_g": episodio,
        "supera_episodio": gramos >= episodio,
    }


def calcular(volumen_ml, graduacion, bebidas, sexo):
    """UBE totales (1 UBE = 10 g de alcohol puro)."""
    return detalle(volumen_ml, graduacion, bebidas, sexo)["ube"]
