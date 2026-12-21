"""Multa y puntos por exceso de velocidad captado por cinemómetro (radar), con el margen de tolerancia de la DGT.

Fuentes:
- Real Decreto Legislativo 6/2015 (texto refundido de la Ley de Tráfico), BOE-A-2015-11722, texto consolidado (actualización
  26/06/2026): Anexo IV «Cuadro de sanciones y puntos por exceso de velocidad» (límite de 20 a 130 km/h, tramos de velocidad,
  multa y puntos) y artículo 94 (pago voluntario dentro de 20 días naturales: reducción del 50 % de la sanción).
- DGT (revista.dgt.es, 19/02/2015, «Medidas de la DGT para gestionar la velocidad»): umbral de tolerancia de 7 km/h si la
  velocidad es inferior a 100 km/h y del 7 % por encima, para todos los radares fijos y móviles; ejemplos: activación a
  109 km/h con límite 100 -> 7 % = 7,63 -> 8 -> 101 km/h; 120 con límite 110 -> 8,4 -> 9 -> 111; 131 con límite 120 -> 9,17 -> 10 -> 121.

Método: velocidad corregida = registrada - margen (7 km/h si registrada <= 100; si es mayor, el 7 % redondeado al alza al km/h
entero, como en los ejemplos de la DGT). Con la velocidad corregida se busca el tramo del Anexo IV para el límite elegido.
Sin margen la velocidad corregida es la registrada. Si la corregida no supera el límite no hay sanción.
"""
import math

LIMITES = (20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130)
# Anexo IV: para cada límite, última velocidad de cada tramo (la primera de cada tramo es la última del anterior + 1; la del
# primero es el límite + 1). Tramos: grave 100 EUR sin puntos, grave 300 EUR 2 puntos, grave 400 EUR 4 puntos,
# grave 500 EUR 6 puntos y, por encima, muy grave 600 EUR 6 puntos.
TOPES = {
    20: (40, 50, 60, 70), 30: (50, 60, 70, 80), 40: (60, 70, 80, 90), 50: (70, 80, 90, 100),
    60: (90, 110, 120, 130), 70: (100, 120, 130, 140), 80: (110, 130, 140, 150), 90: (120, 140, 150, 160),
    100: (130, 150, 160, 170), 110: (140, 160, 170, 180), 120: (150, 170, 180, 190), 130: (150, 170, 180, 190),
}
SANCIONES = ((100, 0, "grave"), (300, 2, "grave"), (400, 4, "grave"), (500, 6, "grave"), (600, 6, "muy_grave"))


def tramos(limite):
    """Lista de tramos del Anexo IV para un límite: desde, hasta (None = sin tope), multa, puntos, calificación."""
    t = TOPES[limite]
    salida, desde = [], limite + 1
    for i, (multa, puntos, cal) in enumerate(SANCIONES):
        hasta = t[i] if i < 4 else None
        salida.append({"desde": desde, "hasta": hasta, "multa": multa, "puntos": puntos, "calificacion": cal})
        if hasta is not None:
            desde = hasta + 1
    return salida


def margen_dgt(registrada):
    return 7 if registrada <= 100 else math.ceil(registrada * 7 / 100 - 1e-9)


def _sancion(limite, corregida):
    if corregida <= limite:
        return None
    return next(t for t in tramos(limite) if corregida >= t["desde"] and (t["hasta"] is None or corregida <= t["hasta"]))


def detalle(limite, velocidad, margen=1):
    if isinstance(limite, bool) or limite not in LIMITES:
        raise ValueError("limite")
    if isinstance(velocidad, bool) or not isinstance(velocidad, (int, float)) or velocidad != int(velocidad) or not (1 <= velocidad <= 300):
        raise ValueError("velocidad")
    if margen not in (0, 1):
        raise ValueError("margen")
    velocidad = int(velocidad)
    m = margen_dgt(velocidad) if margen == 1 else 0
    corregida = velocidad - m
    s = _sancion(limite, corregida)
    # velocidad registrada mínima que ya se sanciona
    minima = next(v for v in range(limite + 1, 400) if v - (margen_dgt(v) if margen == 1 else 0) > limite)
    return {
        "margen_kmh": m, "velocidad_corregida": corregida, "exceso": corregida - limite, "minima_sancionable": minima,
        "multa": s["multa"] if s else 0,
        "multa_pronto_pago": s["multa"] / 2 if s else 0,
        "puntos": s["puntos"] if s else 0,
        "muy_grave": 1 if s and s["calificacion"] == "muy_grave" else 0,
        "sancionado": 1 if s else 0,
        "desde": s["desde"] if s else 0, "hasta": (s["hasta"] if s["hasta"] is not None else 0) if s else 0,
        "tramos": tramos(limite),
    }


def calcular(limite, velocidad, margen=1):
    """Multa en euros (sin reducción por pronto pago)."""
    return detalle(limite, velocidad, margen)["multa"]
