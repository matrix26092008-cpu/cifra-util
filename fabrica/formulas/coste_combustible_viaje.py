"""Litros y coste de combustible de un viaje.

El consumo oficial de un turismo se expresa en litros por cada 100 kilómetros (l/100 km), según el Real Decreto 837/2002
(BOE núm. 185, 3-8-2002). Por tanto: litros = distancia (km) × consumo (l/100 km) / 100; coste = litros × precio por litro;
por persona = coste / personas. El consumo y el precio los pone el usuario.
"""


def detalle(distancia_km, consumo_l100, precio_litro, personas=1):
    if not (0 < distancia_km <= 100000):
        raise ValueError("distancia fuera de rango")
    if not (0 < consumo_l100 <= 100):
        raise ValueError("consumo fuera de rango")
    if not (0 <= precio_litro <= 20):
        raise ValueError("precio fuera de rango")
    if not (personas == int(personas) and 1 <= personas <= 100):
        raise ValueError("personas fuera de rango")
    litros = distancia_km * consumo_l100 / 100
    coste = litros * precio_litro
    return {"litros": litros, "coste": coste, "coste_persona": coste / personas, "coste_km": coste / distancia_km,
            "sensibilidad": [{"factor": f, "consumo": consumo_l100 * f, "coste": litros * f * precio_litro}
                             for f in (0.8, 0.9, 1.0, 1.1, 1.2)]}


def calcular(distancia_km, consumo_l100, precio_litro, personas=1):
    """Coste total del combustible del viaje."""
    return detalle(distancia_km, consumo_l100, precio_litro, personas)["coste"]
