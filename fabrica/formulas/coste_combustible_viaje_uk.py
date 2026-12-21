"""Combustible y coste de un viaje en millas, mpg imperial y precio por litro (Reino Unido).

Fuente: Vehicle Certification Agency (gov.uk), «Fuel cost»: el coste se calcula con el consumo combinado imperial en mpg, el coste por litro y 4,546 para pasar litros a galones imperiales; aquí se usa el valor legal del galón imperial, 4,54609 dm³ = litros (Weights and Measures Act 1985, anexo 1).
    galones = millas / mpg
    litros = galones × 4,54609; coste = litros × precio por litro
El consumo y el precio los pone el usuario.
"""
L_GALON_IMP = 4.54609

def detalle(distancia_mi, consumo_mpg, precio_litro, personas=1):
    if not (0 < distancia_mi <= 60000):
        raise ValueError("distancia fuera de rango")
    if not (0 < consumo_mpg <= 500):
        raise ValueError("consumo fuera de rango")
    if not (0 <= precio_litro <= 20):
        raise ValueError("precio fuera de rango")
    if not (personas == int(personas) and 1 <= personas <= 100):
        raise ValueError("personas fuera de rango")
    galones = distancia_mi / consumo_mpg
    litros = galones * L_GALON_IMP
    coste = litros * precio_litro
    return {"galones": galones, "litros": litros, "coste": coste, "coste_persona": coste / personas, "coste_milla": coste / distancia_mi,
            "sensibilidad": [{"factor": f, "consumo": consumo_mpg * f,
                              "coste": distancia_mi / (consumo_mpg * f) * L_GALON_IMP * precio_litro}
                             for f in (0.8, 0.9, 1.0, 1.1, 1.2)]}


def calcular(distancia_mi, consumo_mpg, precio_litro, personas=1):
    """Coste total del combustible del viaje."""
    return detalle(distancia_mi, consumo_mpg, precio_litro, personas)["coste"]
