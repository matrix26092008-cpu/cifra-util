"""Gasto de agua del hogar en litros por persona y día, frente al consumo medio de los hogares del INE.

Fuente oficial: INE, «Estadística sobre el Suministro y Saneamiento del Agua. Año 2024» (nota de prensa del 2 de julio de 2026,
https://www.ine.es/dyngs/Prensa/ESSA2024.htm): «El consumo medio de agua de los hogares fue de 128 litros por habitante y día en
2024» y tabla por comunidades y ciudades autónomas. El INE lo calcula como «el cociente entre el volumen total de agua registrada
y distribuida a los hogares y la población residente».

    litros por persona y día = consumo (m³) · 1000 / (personas · días del periodo)
    diferencia = tus litros − litros de referencia del INE;  diferencia % = diferencia / referencia · 100
    m³ al año = litros por persona y día · personas · 365 / 1000
"""
# Litros por habitante y día en 2024 (INE, nota de prensa ESSA2024, tabla «Consumo medio de agua de los hogares»).
REFERENCIA_INE_2024 = {
    "nacional": 128, "cantabria": 186, "castilla_la_mancha": 172, "asturias": 161, "castilla_y_leon": 161,
    "navarra": 153, "comunitat_valenciana": 151, "murcia": 141, "illes_balears": 136, "andalucia": 130,
    "ceuta_melilla": 129, "madrid": 128, "aragon": 125, "canarias": 119, "extremadura": 118, "la_rioja": 116,
    "galicia": 115, "cataluna": 100, "pais_vasco": 79,
}


def _num(x):
    return not isinstance(x, bool) and isinstance(x, (int, float)) and x == x


def detalle(personas, consumo_m3, dias, comunidad="nacional"):
    if not (_num(personas) and personas == int(personas) and 1 <= personas <= 50):
        raise ValueError("personas")
    if not (_num(consumo_m3) and 0 < consumo_m3 <= 100000):
        raise ValueError("consumo_m3")
    if not (_num(dias) and dias == int(dias) and 1 <= dias <= 3650):
        raise ValueError("dias")
    if comunidad not in REFERENCIA_INE_2024:
        raise ValueError("comunidad")
    litros = consumo_m3 * 1000 / (personas * dias)
    ref = REFERENCIA_INE_2024[comunidad]
    dif = litros - ref
    return {"litros_persona_dia": litros, "referencia": ref, "diferencia_litros": dif, "diferencia_pct": dif / ref * 100,
            "litros_hogar_dia": consumo_m3 * 1000 / dias, "m3_anio_hogar": litros * personas * 365 / 1000,
            "m3_anio_referencia": ref * personas * 365 / 1000, "referencia_nacional": REFERENCIA_INE_2024["nacional"]}


def calcular(personas, consumo_m3, dias, comunidad="nacional"):
    """Litros por persona y día del hogar."""
    return detalle(personas, consumo_m3, dias, comunidad)["litros_persona_dia"]
