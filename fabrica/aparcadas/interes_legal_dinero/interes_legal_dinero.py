"""Intereses al interés legal del dinero entre dos fechas, con los tipos anuales de las Leyes de Presupuestos (BOE).

Fuente: artículo 1108 del Código Civil (BOE-A-1889-4763) y artículo 1 de la Ley 24/1984 (BOE-A-1984-14938,
https://www.boe.es/buscar/act.php?id=BOE-A-1984-14938); el tipo de cada año figura en data/interes_legal_dinero.json,
con la referencia BOE de la disposición adicional «Interés legal del dinero» de cada Ley de Presupuestos.
    Interés SIMPLE (sin anatocismo). Por cada año natural: intereses = capital · tipo · días / días del año (365 o 366)
    días = días transcurridos entre la fecha inicial y la final (la inicial no cuenta, la final sí).
Solo admite fechas de años con tipo comprobado en el BOE (no hay datos de 2019, 2020, 2024-2026).
"""
import datetime as dt
import json
import re
from functools import lru_cache
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data"
_RX = re.compile(r"^\d{4}-\d{2}-\d{2}$")


@lru_cache(maxsize=1)
def _tipos():
    d = json.loads((DATA / "interes_legal_dinero.json").read_text(encoding="utf-8"))
    return {int(o["periodo"]): o["valor"] for o in d["series"][0]["observaciones"]}


def _fecha(txt, campo):
    if not (isinstance(txt, str) and _RX.match(txt)):
        raise ValueError(campo)
    try:
        return dt.date.fromisoformat(txt)
    except ValueError:
        raise ValueError(campo) from None


def detalle(capital, desde, hasta):
    if not (isinstance(capital, (int, float)) and 0 < capital <= 1e12):
        raise ValueError("capital")
    d, h = _fecha(desde, "desde"), _fecha(hasta, "hasta")
    if h < d:
        raise ValueError("orden")
    tipos = _tipos()
    tramos, total, dias_tot = [], 0.0, 0
    for anio in range(d.year, h.year + 1):
        ini = max(d, dt.date(anio, 1, 1))
        fin = min(h, dt.date(anio + 1, 1, 1))
        dias = (fin - ini).days
        if dias <= 0:
            continue
        if anio not in tipos:
            raise ValueError("sin_tipo")
        base = (dt.date(anio + 1, 1, 1) - dt.date(anio, 1, 1)).days
        i = capital * tipos[anio] / 100 * dias / base
        tramos.append({"anio": anio, "dias": dias, "dias_anio": base, "tipo": tipos[anio], "intereses": i})
        total += i
        dias_tot += dias
    return {"intereses": total, "total": capital + total, "dias": dias_tot, "tramos": tramos}


def calcular(capital, desde, hasta):
    """Intereses (€) al interés legal del dinero."""
    return detalle(capital, desde, hasta)["intereses"]
