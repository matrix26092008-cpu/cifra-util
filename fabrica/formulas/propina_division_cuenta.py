"""Total de una cuenta con propina y parte que paga cada persona.

Fuente: Instituto Nacional de Estadística (INE), «Manual básico de estadística», capítulo 6 «Trabajar con porcentajes»
(https://www.ine.es/ine/oposiciones/temario_2021/manual_basico_estadistica.pdf): un porcentaje p de una cantidad es
cantidad · p / 100. El reparto a partes iguales es la división entre el número de personas.

    propina = cuenta · p / 100     total = cuenta + propina     por persona = total / n
La propina es voluntaria y su porcentaje lo decide quien paga: la calculadora no recomienda ninguno.
"""
TABLA = (0, 5, 10, 15, 20)


def detalle(cuenta, propina_pct, personas):
    def num(x):
        return not isinstance(x, bool) and isinstance(x, (int, float)) and x == x
    if not (num(cuenta) and 0 < cuenta <= 1e7):
        raise ValueError("cuenta")
    if not (num(propina_pct) and 0 <= propina_pct <= 100):
        raise ValueError("propina_pct")
    if not (num(personas) and 1 <= personas <= 1000 and personas == int(personas)):
        raise ValueError("personas")
    propina = cuenta * propina_pct / 100
    total = cuenta + propina
    return {"propina": propina, "total": total, "por_persona": total / personas,
            "propina_por_persona": propina / personas, "cuenta_por_persona": cuenta / personas,
            "tabla": [{"pct": p, "propina": cuenta * p / 100, "total": cuenta + cuenta * p / 100,
                       "por_persona": (cuenta + cuenta * p / 100) / personas} for p in TABLA]}


def calcular(cuenta, propina_pct, personas):
    """Importe total con propina (€)."""
    return detalle(cuenta, propina_pct, personas)["total"]
