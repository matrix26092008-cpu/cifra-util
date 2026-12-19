"""Ingreso mínimo vital 2026: cuantía mensual = renta garantizada − ingresos del año anterior / 12 (art. 13 Ley 19/2021,
BOE-A-2021-21007, redacción vigente desde el 10/04/2026). Renta garantizada individual 2026 = pensión no contributiva
anual (8.803,20 €, art. 2.5 del RDL 3/2026 / RD 241/2026) / 12 = 733,60 €; +30 % por miembro adicional desde el 2.º, hasta
220 %; +22 % de la individual si la unidad es monoparental; +22 % si hay alguien con discapacidad ≥ 65 %.
Si sale menos de 10 €/mes no se reconoce. No incluye el complemento de ayuda para la infancia, el incremento por
alquiler, la exención de ingresos por trabajo ni los requisitos de patrimonio y acceso."""
from __future__ import annotations

import math

PNC_ANUAL_2026 = 8803.20


def _r2(x):
    """Redondeo a céntimos, mitad hacia arriba (igual que Math.round en puro.js)."""
    return math.floor(x * 100 + 0.5) / 100


def _ent(v, nombre, lo, hi):
    try:
        f = float(v)
    except (TypeError, ValueError):
        raise ValueError(nombre)
    if f != f or f != int(f) or f < lo or f > hi:
        raise ValueError(nombre)
    return int(f)


def detalle(adultos, menores=0, monoparental=False, discapacidad65=False, ingresos_anuales=0) -> dict:
    a = _ent(adultos, "adultos", 1, 10)
    m = _ent(menores, "menores", 0, 15)
    mono = bool(monoparental)
    if mono and (a != 1 or m < 1):
        raise ValueError("monoparental")
    try:
        ing = float(ingresos_anuales)
    except (TypeError, ValueError):
        raise ValueError("ingresos_anuales")
    if ing != ing or ing < 0 or ing > 1_000_000:
        raise ValueError("ingresos_anuales")
    ind = PNC_ANUAL_2026 / 12
    factor = min(1 + 0.3 * (a + m - 1), 2.2)
    rg = ind * factor + (0.22 * ind if mono else 0) + (0.22 * ind if discapacidad65 else 0)
    rg = _r2(rg)
    dif = _r2(rg - ing / 12)
    cuantia = dif if dif >= 10 else 0.0
    return {"renta_garantizada": rg, "renta_individual": _r2(ind), "factor_pct": round(factor * 100),
            "ingresos_mensuales": _r2(ing / 12), "cuantia_mensual": cuantia, "cuantia_anual": _r2(cuantia * 12),
            "sin_derecho_por_ingresos": dif < 10}


def calcular(**e) -> float:
    return detalle(**e)["cuantia_mensual"]
