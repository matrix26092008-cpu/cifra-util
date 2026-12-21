"""Emisiones de CO2 equivalente de un trayecto por carretera con los factores por kilómetro de la Base Carbone® de la ADEME.

Fuente oficial: ADEME, Base Carbone® V23.6 (data.ademe.fr, jeu «base-carboner»), valor 2026, total de los postes Amont + Combustion + Fabrication, kgCO2e/km.
Emisiones = factor × km del trayecto (× 2 si es ida y vuelta); por persona = emisiones / ocupantes.
El mismo cálculo está en fabrica/calculadoras/emisiones_co2_trayecto_fr/puro.js.
"""
# factores en kg CO2e por km (orden = orden de la lista de la pantalla)
FACTORES = (
    ("voiture_moyenne", 0.256),
    ("moto_250", 0.087),
    ("moto_plus_250", 0.217),
)
FACTOR = dict(FACTORES)
TRAYECTOS = ("ida", "ida_vuelta")


def detalle(vehiculo, distancia_km, trayecto, ocupantes):
    if vehiculo not in FACTOR:
        raise ValueError("vehiculo")
    if not (0 < distancia_km <= 20000):
        raise ValueError("distancia_km")
    if trayecto not in TRAYECTOS:
        raise ValueError("trayecto")
    if not (ocupantes == int(ocupantes) and 1 <= ocupantes <= 9):
        raise ValueError("ocupantes")
    km = distancia_km * (2 if trayecto == "ida_vuelta" else 1)
    kg = FACTOR[vehiculo] * km
    return {
        "factor": FACTOR[vehiculo],
        "km_totales": km,
        "kg_total": kg,
        "kg_persona": kg / ocupantes,
        "tabla": [{"vehiculo": v, "factor": f, "kg": f * km} for v, f in FACTORES],
    }


def calcular(vehiculo, distancia_km, trayecto, ocupantes):
    """kg de CO2e del trayecto completo (del vehículo, no por persona)."""
    return detalle(vehiculo, distancia_km, trayecto, ocupantes)["kg_total"]
