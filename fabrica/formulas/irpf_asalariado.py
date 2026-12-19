"""IRPF anual estimado de un asalariado (solo rendimientos del trabajo, régimen común): cuota íntegra estatal + autonómica.

Reutiliza la fórmula ya verificada `irpf_cuota_integra` (Ley 35/2006, arts. 19.2, 20, 56-58, 61, 63 y 74; escalas y
mínimos autonómicos del Manual práctico de Renta 2025 de la AEAT, en data/impuestos_irpf_escala.json).
Parte estatal: los arts. 20, 57, 58 y 63 no han cambiado desde 2024/2021/2015 (BOE consolidado), así que vale igual para
2025 y 2026. Parte autonómica: escalas y mínimos de 2025 (las de 2026 no están aún en un manual oficial de la AEAT).

No incluye deducciones (estatales ni autonómicas, ni la de rendimientos del trabajo de importes bajos, ni la de Ceuta y
Melilla), rentas del ahorro, mínimos por ascendientes o discapacidad, tributación conjunta, País Vasco ni Navarra.
"""
from __future__ import annotations

import math

import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("irpf_cuota_integra", Path(__file__).with_name("irpf_cuota_integra.py"))
_m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_m)

CCAA = list(_m.datos()["escala_general"]["autonomicas"])


def _r2(x):
    """Redondeo a céntimos, mitad hacia arriba (igual que Math.round en puro.js)."""
    return math.floor(x * 100 + 0.5) / 100


def _num(v, nombre, lo, hi, entero=False):
    try:
        f = float(v)
    except (TypeError, ValueError):
        raise ValueError(nombre)
    if f != f or f < lo or f > hi or (entero and f != int(f)):
        raise ValueError(nombre)
    return int(f) if entero else f


def detalle(bruto, cotizaciones, ccaa, edad=30, hijos=0, menores3=0, hijos_compartidos=False) -> dict:
    bruto = _num(bruto, "bruto", 0, 1_000_000)
    cot = _num(cotizaciones, "cotizaciones", 0, bruto)
    if ccaa not in CCAA:
        raise ValueError("ccaa")
    edad = _num(edad, "edad", 16, 120, True)
    hijos = _num(hijos, "hijos", 0, 15, True)
    menores3 = _num(menores3, "menores3", 0, hijos, True)
    fam = dict(edad=edad, hijos=hijos, menores3=menores3, hijos_compartidos=bool(hijos_compartidos))
    base = _m.base_trabajo(bruto, cot)
    min_e = _m.minimo("estatal", ccaa, **fam)
    min_a = _m.minimo("autonomica", ccaa, **fam)
    ce = _m.cuota_integra("estatal", ccaa, base, 0, min_e, min_a)
    ca = _m.cuota_integra("autonomica", ccaa, base, 0, min_e, min_a)
    total = _r2(ce + ca)
    return {"base_liquidable": base, "minimo_estatal": min_e, "minimo_autonomico": min_a, "cuota_estatal": ce,
            "cuota_autonomica": ca, "cuota_total": total, "tipo_medio": _r2(total / bruto * 100) if bruto else 0.0,
            "neto_anual": _r2(bruto - cot - total), "neto_mensual_12": _r2((bruto - cot - total) / 12)}


def calcular(**e) -> float:
    return detalle(**e)["cuota_total"]
