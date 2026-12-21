"""Unidades de Bebida Estándar (UBE) de una bebida alcohólica y comparación con los límites de bajo riesgo del Ministerio de Sanidad.

Fuente oficial: Ministerio de Sanidad, «Límites de Consumo de Bajo Riesgo de Alcohol. Actualización del riesgo relacionado con los
niveles de consumo de alcohol, el patrón de consumo y el tipo de bebida» (2020). En España 1 UBE = 10 g de alcohol puro; límites de
consumo promedio de bajo riesgo: 20 g/día (2 UBE) en hombres y 10 g/día (1 UBE) en mujeres; consumo intensivo (binge drinking):
60 g o más (6 UBE) en hombres y 40 g o más (4 UBE) en mujeres en una sesión. «No existe un nivel de consumo seguro de alcohol.»
Gramos de alcohol puro = volumen de la bebida × graduación (% vol) / 100 × densidad del etanol. Densidad del etanol: 0,7893 g/cm³ a
20 °C (PubChem, NIH/NLM, registro HSDB), redondeada a 0,789 g/ml.
Variantes por país (parámetro «region»; por defecto «es»), cada una con su definición oficial:
  us: NIAAA/CDC (EE. UU.): 1 bebida estándar = 14 g (0,6 fl oz) de alcohol puro; consumo moderado: ≤ 2 bebidas al día (hombres) y ≤ 1 (mujeres);
      consumo intensivo (binge): ≥ 5 (hombres) o ≥ 4 (mujeres) en una ocasión. https://www.niaaa.nih.gov/alcohols-effects-health/what-standard-drink
      y https://www.cdc.gov/alcohol/about-alcohol-use/index.html (abiertas el 2026-12-21).
  gb: NHS (Reino Unido): 1 unidad = 10 ml (8 g) de alcohol puro; unidades = ml × ABV / 1000; no más de 14 unidades a la semana, hombres y mujeres.
      https://www.nhs.uk/live-well/alcohol-advice/calculating-alcohol-units/ (abierta el 2026-12-21).
  de: BIÖG «Alkohol? Kenn dein Limit.»: gramos = ml × % vol / 100 × 0,8; un Standardglas contiene 10 a 12 g (se usa 12 g, como en sus ejemplos y en
      «24 g = dos Standardgläser»); referencia de 24 g por semana (DGE 2024, citada por el BIÖG).
      https://www.kenn-dein-limit.de/haeufige-fragen-zum-thema-alkohol/ (abierta el 2026-12-21).
El mismo cálculo está en fabrica/calculadoras/alcohol_unidades/puro.js.
"""
GRAMOS_UBE = 10.0
DENSIDAD_ETANOL = 0.789  # g/ml
LIMITE_DIA_G = {"hombre": 20.0, "mujer": 10.0}
EPISODIO_G = {"hombre": 60.0, "mujer": 40.0}
# Parámetros por país: gramos por unidad, densidad, límite (por día o por semana), consumo intensivo y si distingue sexo.
REGIONES = {
    "es": {"g_unidad": 10.0, "dens": 0.789, "limite": LIMITE_DIA_G, "episodio": EPISODIO_G, "sexo": True},
    "us": {"g_unidad": 14.0, "dens": 0.789, "limite": {"hombre": 28.0, "mujer": 14.0}, "episodio": {"hombre": 70.0, "mujer": 56.0}, "sexo": True},
    "gb": {"g_unidad": 8.0, "dens": 0.8, "limite": {"hombre": 112.0, "mujer": 112.0}, "episodio": None, "sexo": False},
    "de": {"g_unidad": 12.0, "dens": 0.8, "limite": {"hombre": 24.0, "mujer": 24.0}, "episodio": None, "sexo": False},
}


def detalle(volumen_ml, graduacion, bebidas, sexo="hombre", region="es"):
    if region not in REGIONES:
        raise ValueError("region")
    r = REGIONES[region]
    if r["sexo"] and sexo not in r["limite"]:
        raise ValueError("sexo")
    if not r["sexo"] and sexo not in r["limite"]:
        sexo = "hombre"
    if not (0 < volumen_ml <= 5000):
        raise ValueError("volumen_ml")
    if not (0 < graduacion <= 96):
        raise ValueError("graduacion")
    if not (0 < bebidas <= 100):
        raise ValueError("bebidas")
    etanol_ml = volumen_ml * graduacion / 100
    gramos_bebida = etanol_ml * r["dens"]
    gramos = gramos_bebida * bebidas
    limite = r["limite"][sexo]
    episodio = r["episodio"][sexo] if r["episodio"] else None
    u = r["g_unidad"]
    return {
        "ube": gramos / u,
        "ube_bebida": gramos_bebida / u,
        "gramos": gramos,
        "gramos_bebida": gramos_bebida,
        "etanol_ml": etanol_ml * bebidas,
        "limite_g": limite,
        "limite_ube": limite / u,
        "pct_limite": gramos / limite * 100,
        "supera_limite": gramos > limite,
        "episodio_g": episodio,
        "supera_episodio": bool(episodio) and gramos >= episodio,
    }


def calcular(volumen_ml, graduacion, bebidas, sexo="hombre", region="es"):
    """Unidades de bebida estándar totales (UBE en España, standard drinks en EE. UU., units en Reino Unido, Standardgläser en Alemania)."""
    return detalle(volumen_ml, graduacion, bebidas, sexo, region)["ube"]
