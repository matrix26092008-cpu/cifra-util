"""Emisiones de CO2 equivalente de un trayecto por carretera con los factores por kilómetro del MITECO.

Fuente oficial: Ministerio para la Transición Ecológica y el Reto Demográfico (MITECO), Registro de huella de carbono, compensación y
proyectos de absorción de dióxido de carbono, «Factores de emisión 2007-2025» (versión V6, publicada el 7/5/2026), pestaña
«3. Vehículos y maquinaria», apartado «A. Transporte por carretera», opción A.2 «distancia recorrida (km)», factores de emisión en
kg CO2e por km del año 2025. Son emisiones directas (alcance 1) del combustible por vehículo y kilómetro; no incluyen lubricantes.
Emisiones = factor × km del trayecto (× 2 si es ida y vuelta); por persona = emisiones / ocupantes.
El mismo cálculo está en fabrica/calculadoras/emisiones_co2_trayecto/puro.js.
"""
# kg CO2e por km, año 2025, tabla oficial del MITECO (orden = orden de la lista de la pantalla)
FACTORES = (
    ("turismo_gasolina", 0.183),
    ("turismo_gasoleo", 0.159),
    ("turismo_glp", 0.186),
    ("turismo_gnc", 0.181),
    ("furgoneta_gasolina", 0.238),
    ("furgoneta_gasoleo", 0.243),
    ("motocicleta", 0.099),
    ("ciclomotor", 0.058),
    ("camion_gasoleo", 0.768),
    ("autobus_gasoleo", 0.981),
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
    if not (ocupantes == int(ocupantes) and 1 <= ocupantes <= 60):
        raise ValueError("ocupantes")
    km = distancia_km * (2 if trayecto == "ida_vuelta" else 1)
    kg = FACTOR[vehiculo] * km
    return {
        "factor": FACTOR[vehiculo],
        "km_totales": km,
        "kg_total": kg,
        "kg_persona": kg / ocupantes,
        "g_km_persona": FACTOR[vehiculo] * 1000 / ocupantes,
        "tabla": [{"vehiculo": v, "factor": f, "kg": f * km} for v, f in FACTORES],
    }


def calcular(vehiculo, distancia_km, trayecto, ocupantes):
    """kg de CO2e del trayecto completo (del vehículo, no por persona)."""
    return detalle(vehiculo, distancia_km, trayecto, ocupantes)["kg_total"]
