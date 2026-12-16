"""Compara ofertas por precio por unidad de medida (kg, litro o unidad).

Fuente: Real Decreto 3423/2000, de 15 de diciembre, por el que se regula la indicación de los precios de los productos
ofrecidos a los consumidores y usuarios (BOE-A-2000-24118), art. 2.b: «Precio por unidad de medida»: el precio final, incluidos
el IVA y todos los demás impuestos, por un kilogramo, un litro, un metro, un metro cuadrado o un metro cúbico del producto o
una unidad de producto; y art. 3.2: se indica el precio por unidad de medida para facilitar la comparación.
https://www.boe.es/buscar/act.php?id=BOE-A-2000-24118

    precio por unidad de medida = precio final (con IVA) / cantidad expresada en kg, l o unidades
Se pueden comparar de 2 a 3 ofertas de la misma magnitud (peso, volumen o unidades).
"""
UNIDADES = {"g": ("kg", 0.001), "kg": ("kg", 1.0), "ml": ("l", 0.001), "cl": ("l", 0.01), "l": ("l", 1.0), "ud": ("ud", 1.0)}
# Factor exacto como fracción para evitar errores de coma flotante: cantidad_base = cantidad * num / den
_FACTOR = {"g": (1, 1000), "kg": (1, 1), "ml": (1, 1000), "cl": (1, 100), "l": (1, 1), "ud": (1, 1)}


def _ppu(precio, cantidad, unidad, campo):
    def num(x):
        return not isinstance(x, bool) and isinstance(x, (int, float)) and x == x
    if not (num(precio) and 0 < precio <= 1e6):
        raise ValueError("precio_" + campo)
    if not (num(cantidad) and 0 < cantidad <= 1e6):
        raise ValueError("cantidad_" + campo)
    if unidad not in UNIDADES:
        raise ValueError("unidad_" + campo)
    n, d = _FACTOR[unidad]
    return precio * d / (cantidad * n), UNIDADES[unidad][0]


def detalle(precio_a, cantidad_a, unidad_a, precio_b, cantidad_b, unidad_b,
            precio_c=None, cantidad_c=None, unidad_c=None):
    ofertas = [("a", precio_a, cantidad_a, unidad_a), ("b", precio_b, cantidad_b, unidad_b)]
    if precio_c is not None or cantidad_c is not None:
        ofertas.append(("c", precio_c, cantidad_c, unidad_c))
    valores, base = {}, None
    for k, p, c, u in ofertas:
        v, b = _ppu(p, c, u, k)
        if base is not None and b != base:
            raise ValueError("unidad_" + k)
        base = b
        valores[k] = v
    minimo = min(valores.values())
    maximo = max(valores.values())
    mejores = [k for k, v in valores.items() if abs(v - minimo) <= 1e-9 * max(1.0, minimo)]
    return {"unidad_base": base, "ppu_a": valores["a"], "ppu_b": valores["b"], "ppu_c": valores.get("c"),
            "mejor": mejores[0], "empate": len(mejores) > 1, "mejor_ppu": minimo, "ahorro_pct": (maximo - minimo) / maximo * 100}


def calcular(precio_a, cantidad_a, unidad_a, precio_b, cantidad_b, unidad_b,
             precio_c=None, cantidad_c=None, unidad_c=None):
    """Precio por unidad de medida de la oferta más barata (€/kg, €/l o €/ud)."""
    return detalle(precio_a, cantidad_a, unidad_a, precio_b, cantidad_b, unidad_b,
                   precio_c, cantidad_c, unidad_c)["mejor_ppu"]
