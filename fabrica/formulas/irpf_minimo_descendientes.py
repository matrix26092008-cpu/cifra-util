"""Mínimo por descendientes del IRPF (art. 58 Ley 35/2006, sin cambios desde 2015) y su efecto en la cuota.

Estatal: 2.400 € el 1.º, 2.700 € el 2.º, 4.000 € el 3.º, 4.500 € el 4.º y siguientes, + 2.800 € por cada menor de 3 años;
si los padres conviven con el hijo y ambos tienen derecho, se reparte a partes iguales (art. 61.1.ª).
Autonómico: importes propios de cada comunidad (Manual práctico de Renta 2025 de la AEAT, data/impuestos_irpf_escala.json).
Ahorro en la cuota (art. 63.1.2.º y 74): escala(mínimo contribuyente + descendientes) − escala(mínimo contribuyente),
suponiendo que la base liquidable general es al menos igual al mínimo total.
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


def _ent(v, nombre, lo, hi):
    try:
        f = float(v)
    except (TypeError, ValueError):
        raise ValueError(nombre)
    if f != f or f != int(f) or f < lo or f > hi:
        raise ValueError(nombre)
    return int(f)


def detalle(ccaa, hijos, menores3=0, hijos_compartidos=False) -> dict:
    if ccaa not in CCAA:
        raise ValueError("ccaa")
    hijos = _ent(hijos, "hijos", 0, 15)
    menores3 = _ent(menores3, "menores3", 0, hijos)
    comp = bool(hijos_compartidos)
    c_e = _m.minimo("estatal", ccaa)
    c_a = _m.minimo("autonomica", ccaa)
    t_e = _m.minimo("estatal", ccaa, hijos=hijos, menores3=menores3, hijos_compartidos=comp)
    t_a = _m.minimo("autonomica", ccaa, hijos=hijos, menores3=menores3, hijos_compartidos=comp)
    d_e, d_a = _r2(t_e - c_e), _r2(t_a - c_a)
    a_e = _r2(_m.escala("estatal", t_e) - _m.escala("estatal", c_e))
    a_a = _r2(_m.escala(ccaa, t_a) - _m.escala(ccaa, c_a))
    return {"minimo_desc_estatal": d_e, "minimo_desc_autonomico": d_a, "minimo_total_estatal": t_e,
            "minimo_total_autonomico": t_a, "ahorro_estatal": a_e, "ahorro_autonomico": a_a,
            "ahorro_total": _r2(a_e + a_a), "base_minima_necesaria": max(t_e, t_a)}


def calcular(**e) -> float:
    return detalle(**e)["minimo_desc_estatal"]
