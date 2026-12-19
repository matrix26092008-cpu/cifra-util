"""Discos por lado para un peso total de barra según el reglamento técnico de la IPF.

Fuente oficial: IPF Technical Rulebook (vigente desde el 1 de marzo de 2026), apartados 2.3 y 2.4 y regla de que el peso
de la barra debe ser múltiplo de 2,5 kg: barra y collarines pesan 25 kg (collarines de 2,5 kg cada uno, luego barra 20 kg);
discos admitidos: 1,25, 2,5, 5, 10, 15, 20 y 25 kg.
https://www.powerlifting.sport/fileadmin/ipf/data/rules/technical-rules/english/2026_IPF_Technical_Rulebook__effective_01_March_2026__v3.pdf
Convención de la calculadora: se cargan primero los discos más pesados disponibles (de dentro afuera).
"""
DISCOS = (25, 20, 15, 10, 5, 2.5, 1.25)
CLAVES = ("d25", "d20", "d15", "d10", "d5", "d2_5", "d1_25")


def detalle(peso_total, collares="si"):
    if collares not in ("si", "no"):
        raise ValueError("collares no válido")
    base = 25.0 if collares == "si" else 20.0
    if not (base <= peso_total <= 1000):
        raise ValueError("peso fuera de rango")
    if abs(peso_total / 2.5 - round(peso_total / 2.5)) > 1e-9:
        raise ValueError("el peso debe ser múltiplo de 2,5 kg")
    resto = round((peso_total - base) / 2 / 1.25)  # en unidades de 1,25 kg
    r = {"base": base, "por_lado": (peso_total - base) / 2}
    n = 0
    for clave, disco in zip(CLAVES, DISCOS):
        u = round(disco / 1.25)
        r[clave] = resto // u
        resto -= r[clave] * u
        n += r[clave]
    r["discos_total"] = n * 2
    r["discos_lado"] = n
    return r


def calcular(peso_total, collares="si"):
    """Número de discos por lado."""
    return detalle(peso_total, collares)["discos_lado"]
