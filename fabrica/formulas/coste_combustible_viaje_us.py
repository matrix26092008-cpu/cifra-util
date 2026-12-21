"""Combustible y coste de un viaje en millas y galones de EE. UU..

Fuente: Alternative Fuels Data Center (U.S. Department of Energy), metodología de su calculadora de costes: galones = millas / mpg (p. ej. «Highway Gasoline = OAHM (miles) / HMPG (mi/gal)») y coste = galones × precio por galón («Annual Gasoline Cost = Total Annual Gallons * cost ($/gal)»).
    galones = millas / mpg
    coste = galones × precio por galón
El consumo y el precio los pone el usuario.
"""


def detalle(distancia_mi, consumo_mpg, precio_galon, personas=1):
    if not (0 < distancia_mi <= 60000):
        raise ValueError("distancia fuera de rango")
    if not (0 < consumo_mpg <= 500):
        raise ValueError("consumo fuera de rango")
    if not (0 <= precio_galon <= 80):
        raise ValueError("precio fuera de rango")
    if not (personas == int(personas) and 1 <= personas <= 100):
        raise ValueError("personas fuera de rango")
    galones = distancia_mi / consumo_mpg

    coste = galones * precio_galon
    return {"galones": galones, "coste": coste, "coste_persona": coste / personas, "coste_milla": coste / distancia_mi,
            "sensibilidad": [{"factor": f, "consumo": consumo_mpg * f,
                              "coste": distancia_mi / (consumo_mpg * f) * precio_galon}
                             for f in (0.8, 0.9, 1.0, 1.1, 1.2)]}


def calcular(distancia_mi, consumo_mpg, precio_galon, personas=1):
    """Coste total del combustible del viaje."""
    return detalle(distancia_mi, consumo_mpg, precio_galon, personas)["coste"]
