"""Actualizar una cantidad entre dos meses con el índice de precios de consumo general de un país (EE. UU., Reino Unido, Alemania, Francia, Italia).

Variantes por país de «inflacion_ipc»: misma fórmula, con los índices mensuales oficiales de cada país en data/ipc_<pais>.json
(descargados con scripts/descargar_ipc_<pais>.py). `pais` es el código ISO: US (BLS, CPI-U), GB (ONS, CPI), DE (Destatis, VPI),
FR (INSEE, IPC), IT (ISTAT, NIC enlazado a base 2025).
    cantidad actualizada = cantidad · índice(mes final) / índice(mes inicial)      variación % = (cociente − 1) · 100
Los meses se escriben AAAA-MM. Vale también hacia atrás. Un mes sin índice publicado (octubre de 2025 en EE. UU.) no se puede elegir.
"""
import json
import re
from functools import lru_cache
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data"
FICHEROS = {"US": "ipc_eeuu.json", "GB": "ipc_reino_unido.json", "DE": "ipc_alemania.json", "FR": "ipc_francia.json", "IT": "ipc_italia.json"}
_RX = re.compile(r"^(\d{4})-(0[1-9]|1[0-2])$")


@lru_cache(maxsize=None)
def _indices(pais):
    if pais not in FICHEROS:
        raise ValueError("pais")
    d = json.loads((DATA / FICHEROS[pais]).read_text(encoding="utf-8"))
    return {o["periodo"]: o["valor"] for o in d["series"][0]["observaciones"]}


def _mes(txt, campo, idx):
    if not (isinstance(txt, str) and _RX.match(txt)) or txt not in idx:
        raise ValueError(campo)
    return txt


def _sumar(p, k):
    a, m = int(p[:4]), int(p[5:])
    t = a * 12 + (m - 1) + k
    return f"{t // 12}-{t % 12 + 1:02d}"


def detalle(cantidad, desde, hasta, pais):
    idx = _indices(pais)
    if not (isinstance(cantidad, (int, float)) and 0 < cantidad <= 1e12):
        raise ValueError("cantidad")
    d, h = _mes(desde, "desde", idx), _mes(hasta, "hasta", idx)
    cociente = idx[h] / idx[d]
    # un punto cada 12 meses desde el mes inicial y el mes final; los meses sin índice publicado se omiten
    puntos, p = [], d
    paso = 12 if h >= d else -12
    while (p <= h) if paso > 0 else (p >= h):
        puntos.append(p)
        p = _sumar(p, paso)
    if puntos[-1] != h:
        puntos.append(h)
    tabla = [{"periodo": q, "indice": idx[q], "valor": cantidad * idx[q] / idx[d]} for q in puntos if q in idx]
    return {"cantidad_actualizada": cantidad * cociente, "variacion_pct": (cociente - 1) * 100,
            "indice_desde": idx[d], "indice_hasta": idx[h], "diferencia": cantidad * (cociente - 1), "tabla": tabla}


def calcular(cantidad, desde, hasta, pais):
    """Cantidad actualizada (moneda del país)."""
    return detalle(cantidad, desde, hasta, pais)["cantidad_actualizada"]
