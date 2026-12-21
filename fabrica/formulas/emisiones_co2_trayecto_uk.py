"""Emisiones de CO2 equivalente de un trayecto por carretera con los factores por milla del Gobierno del Reino Unido.

Fuente oficial: DESNZ y Defra, «UK Government GHG Conversion Factors for Company Reporting 2026» (conjunto completo, publicado el 11/6/2026), hojas «Passenger vehicles» y «Delivery vehicles», columna «kg CO2e» en millas. Emisiones directas (alcance 1); sin well-to-tank.
Emisiones = factor × millas del trayecto (× 2 si es ida y vuelta); por persona = emisiones / ocupantes.
El mismo cálculo está en fabrica/calculadoras/emisiones_co2_trayecto_uk/puro.js.
"""
# factores en kg CO2e por milla (orden = orden de la lista de la pantalla)
FACTORES = (
    ("car_petrol", 0.25993),
    ("car_diesel", 0.27786),
    ("car_hybrid", 0.20857),
    ("car_lpg", 0.31468),
    ("car_cng", 0.27865),
    ("van_petrol", 0.33643),
    ("van_diesel", 0.41386),
    ("motorbike", 0.18293),
)
FACTOR = dict(FACTORES)
TRAYECTOS = ("ida", "ida_vuelta")


def detalle(vehiculo, distancia_mi, trayecto, ocupantes):
    if vehiculo not in FACTOR:
        raise ValueError("vehiculo")
    if not (0 < distancia_mi <= 12000):
        raise ValueError("distancia_mi")
    if trayecto not in TRAYECTOS:
        raise ValueError("trayecto")
    if not (ocupantes == int(ocupantes) and 1 <= ocupantes <= 9):
        raise ValueError("ocupantes")
    km = distancia_mi * (2 if trayecto == "ida_vuelta" else 1)
    kg = FACTOR[vehiculo] * km
    return {
        "factor": FACTOR[vehiculo],
        "km_totales": km,
        "kg_total": kg,
        "kg_persona": kg / ocupantes,
        "tabla": [{"vehiculo": v, "factor": f, "kg": f * km} for v, f in FACTORES],
    }


def calcular(vehiculo, distancia_mi, trayecto, ocupantes):
    """kg de CO2e del trayecto completo (del vehículo, no por persona)."""
    return detalle(vehiculo, distancia_mi, trayecto, ocupantes)["kg_total"]
