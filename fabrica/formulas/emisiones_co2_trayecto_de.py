"""Emisiones de gases de efecto invernadero de un trayecto por persona con los factores del Umweltbundesamt (Alemania).

Fuente oficial: Umweltbundesamt (UBA), «Vergleich der durchschnittlichen Emissionen einzelner Verkehrsmittel im Personenverkehr in
Deutschland 2024: Linien- und Individualverkehr» (TREMOD 6.71B, 10/2025), columna «Treibhausgase» en g CO2-equivalentes por
kilómetro-persona (g/Pkm), con la ocupación media de la tabla (p. ej. 1,4 personas por Pkw), incluida la producción de la energía.
Emisiones por persona = factor (g/Pkm) × km del trayecto (× 2 si es ida y vuelta) / 1000.
El mismo cálculo está en fabrica/calculadoras/emisiones_co2_trayecto_de/puro.js.
"""
# g CO2e por kilómetro-persona, año de referencia 2024 (orden = orden de la lista de la pantalla)
FACTORES = (
    ("pkw", 164),
    ("pkw_benzin", 165),
    ("pkw_diesel", 175),
    ("pkw_hybrid", 111),
    ("pkw_elektro", 70),
    ("bahn_fern", 26),
    ("bahn_nah", 44),
    ("bus_fern", 30),
    ("bus_nah", 90),
    ("strassenbahn", 42),
    ("flug_inland", 290),
    ("pedelec", 3),
)
FACTOR = dict(FACTORES)
TRAYECTOS = ("ida", "ida_vuelta")


def detalle(modo, distancia_km, trayecto):
    if modo not in FACTOR:
        raise ValueError("modo")
    if not (0 < distancia_km <= 10000):
        raise ValueError("distancia_km")
    if trayecto not in TRAYECTOS:
        raise ValueError("trayecto")
    km = distancia_km * (2 if trayecto == "ida_vuelta" else 1)
    kg = FACTOR[modo] * km / 1000
    return {
        "factor": FACTOR[modo],
        "km_totales": km,
        "kg_persona": kg,
        "tabla": [{"modo": m, "factor": f, "kg": f * km / 1000} for m, f in FACTORES],
    }


def calcular(modo, distancia_km, trayecto):
    """kg de CO2e por persona del trayecto completo."""
    return detalle(modo, distancia_km, trayecto)["kg_persona"]
