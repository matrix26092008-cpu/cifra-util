"""Actualizar una cantidad entre dos meses con el IPC general nacional de España (INE, índice mensual base 2021 = 100).

Fuente: Instituto Nacional de Estadística, IPC (serie IPC251852 «Nacional. Índice general. Índice»), datos en data/ipc_espana.json
(descargados con scripts/descargar_ipc_espana.py). Página de la tabla: https://www.ine.es/jaxiT3/Tabla.htm?t=50902
    cantidad actualizada = cantidad · índice(mes final) / índice(mes inicial)      variación % = (cociente − 1) · 100
Los meses se escriben AAAA-MM. Vale también hacia atrás (mes final anterior al inicial).
"""
import json
import re
from functools import lru_cache
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data"
_RX = re.compile(r"^(\d{4})-(0[1-9]|1[0-2])$")


@lru_cache(maxsize=1)
def _indices():
    d = json.loads((DATA / "ipc_espana.json").read_text(encoding="utf-8"))
    return {o["periodo"]: o["valor"] for o in d["series"][0]["observaciones"]}


def _mes(txt, campo):
    if not (isinstance(txt, str) and _RX.match(txt)):
        raise ValueError(campo)
    if txt not in _indices():
        raise ValueError(campo)
    return txt


def _sumar(p, k):
    a, m = int(p[:4]), int(p[5:])
    t = a * 12 + (m - 1) + k
    return f"{t // 12}-{t % 12 + 1:02d}"


def detalle(cantidad, desde, hasta):
    if not (isinstance(cantidad, (int, float)) and 0 < cantidad <= 1e12):
        raise ValueError("cantidad")
    d, h = _mes(desde, "desde"), _mes(hasta, "hasta")
    idx = _indices()
    cociente = idx[h] / idx[d]
    # un punto cada 12 meses desde el mes inicial, y el mes final
    puntos, p = [], d
    paso = 12 if h >= d else -12
    while (p <= h) if paso > 0 else (p >= h):
        puntos.append(p)
        p = _sumar(p, paso)
    if puntos[-1] != h:
        puntos.append(h)
    tabla = [{"periodo": q, "indice": idx[q], "valor": cantidad * idx[q] / idx[d]} for q in puntos]
    return {"cantidad_actualizada": cantidad * cociente, "variacion_pct": (cociente - 1) * 100,
            "indice_desde": idx[d], "indice_hasta": idx[h], "diferencia": cantidad * (cociente - 1), "tabla": tabla}


def calcular(cantidad, desde, hasta):
    """Cantidad actualizada (€)."""
    return detalle(cantidad, desde, hasta)["cantidad_actualizada"]
