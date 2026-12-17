"""Coste de cargar un coche eléctrico: kWh que sale de la red × precio del kWh.

Fuente de la relación coste = kWh × precio del kWh: IDAE, Guía Práctica de la Energía. Consumo eficiente y responsable (3.ª ed.
revisada y actualizada, 2011), ejemplo de la bombilla («en el recibo eléctrico nos facturan por kilovatios hora (kWh)» y
182.500 Wh × 0,14 euros/kWh = 25,6 euros); PDF abierto y leído el 17/12/2026. El IDAE no publica en esa guía un consumo de
referencia de vehículos eléctricos en kWh/100 km ni el web de coches del IDAE era accesible desde aquí, así que NO hay consumos
de referencia: el consumo (ficha del fabricante o tu cuadro de mandos), el precio del kWh (tu tarifa o el punto de carga) y las
pérdidas de carga (0 si no las conoces) los escribe el usuario.

    kWh de la red = km / 100 × consumo (kWh/100 km) × (1 + pérdidas de carga / 100)
    coste = kWh de la red × precio del kWh

La misma lógica está en fabrica/calculadoras/coste_carga_coche_electrico/puro.js.
"""


def _num(v, campo, minimo, maximo, excluir_minimo=False):
    if isinstance(v, bool) or v in ("", None):
        raise ValueError(campo)
    try:
        x = float(str(v).replace(",", "."))
    except ValueError:
        raise ValueError(campo) from None
    if x != x or not (x > minimo if excluir_minimo else x >= minimo) or x > maximo:
        raise ValueError(campo)
    return x


def detalle(km, consumo_kwh_100km, precio_kwh, perdidas_pct=0):
    k = _num(km, "km", 0, 1000000)
    c = _num(consumo_kwh_100km, "consumo_kwh_100km", 0, 100, True)
    p = _num(precio_kwh, "precio_kwh", 0, 10)
    pe = 0.0 if perdidas_pct in ("", None) else _num(perdidas_pct, "perdidas_pct", 0, 100)
    kwh_100 = c * (1 + pe / 100)
    kwh = k / 100 * kwh_100
    return {"kwh": kwh, "coste": kwh * p, "kwh_100km": kwh_100, "coste_100km": kwh_100 * p, "coste_km": kwh_100 * p / 100,
            "kwh_bateria": k / 100 * c}


def calcular(km, consumo_kwh_100km, precio_kwh, perdidas_pct=0):
    """Coste de la carga en la moneda del precio; el resto va en detalle()."""
    return detalle(km, consumo_kwh_100km, precio_kwh, perdidas_pct)["coste"]
