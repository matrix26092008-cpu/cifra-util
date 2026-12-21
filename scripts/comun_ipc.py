"""Utilidades compartidas por los scripts descargar_ipc_<pais>.py (IPC mensual de EE. UU., Reino Unido, Alemania, Francia e Italia).

Cada script baja la serie oficial del organismo estadístico y la guarda en data/ipc_<pais>.json con el mismo formato
que data/ipc_espana.json: una serie con `fuente` (organismo, URL, licencia, fecha de descarga, sha256) y `observaciones`
[{periodo: "AAAA-MM", valor: índice}], sin meses salteados. Solo biblioteca estándar.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import sys
import urllib.request
from pathlib import Path
from urllib.parse import urlparse

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun import DATA, guardar_json  # noqa: E402,F401
from comun_intl import DOMINIOS_INTL  # noqa: E402

UA = "CifraUtil-datos/1.0 (descarga de estadisticas oficiales; sitio de calculadoras)"
INICIO = "2000-01"  # primer mes que se guarda en las series que empiezan antes (EE. UU., Reino Unido, Alemania)


def pedir(url: str, datos: bytes | None = None, cabeceras: dict | None = None, timeout: int = 180) -> bytes:
    """GET (o POST con `datos`) a un dominio oficial; devuelve los bytes. Hasta 3 intentos."""
    import time
    if urlparse(url).hostname not in DOMINIOS_INTL:
        raise RuntimeError(f"Dominio no permitido: {url}")
    ultimo = None
    for intento in range(1, 4):
        try:
            h = {"User-Agent": UA}
            h.update(cabeceras or {})
            with urllib.request.urlopen(urllib.request.Request(url, data=datos, headers=h), timeout=timeout) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001
            ultimo = e
            time.sleep(2 * intento)
    raise RuntimeError(f"No se pudo descargar {url}: {ultimo}")


def sha(*partes: bytes) -> str:
    h = hashlib.sha256()
    for p in partes:
        h.update(p)
    return h.hexdigest()


def hoy() -> str:
    return dt.date.today().isoformat()


def ordinal(p: str) -> int:
    return int(p[:4]) * 12 + int(p[5:]) - 1


def sin_huecos(idx: dict[str, float], etiqueta: str, permitidos: tuple[str, ...] = ()) -> list[str]:
    """Meses ordenados. Solo se admiten huecos declarados (`permitidos`: meses que el organismo no publicó); cualquier otro aborta."""
    meses = sorted(idx)
    todos = {f"{o // 12}-{o % 12 + 1:02d}" for o in range(ordinal(meses[0]), ordinal(meses[-1]) + 1)}
    faltan = sorted(todos - set(meses))
    if faltan != sorted(permitidos):
        raise SystemExit(f"{etiqueta}: meses sin dato: {faltan}; huecos admitidos: {sorted(permitidos)}")
    return meses


def guardar(nombre: str, idx: dict[str, float], *, descripcion: str, unidad: str, moneda: str, notas: list[str],
            serie_id: str, serie_nombre: str, fuente: dict, decimales: int = 3, huecos: tuple[str, ...] = (), extra_serie: dict | None = None) -> None:
    meses = sin_huecos(idx, nombre, huecos)
    fuente = dict(fuente)
    fuente.setdefault("fecha_descarga", hoy())
    fuente.setdefault("ultima_actualizacion_fuente", fuente["fecha_descarga"])
    obj = {
        "dataset": nombre, "descripcion": descripcion, "unidad": unidad, "moneda": moneda,
        "ultimo_periodo": meses[-1], "primer_periodo": meses[0], "meses_sin_dato": list(huecos), "notas_metodologicas": notas,
        "series": [{"id": serie_id, "nombre": serie_nombre, "fuente": fuente,
                    "observaciones": [{"periodo": m, "valor": round(idx[m], decimales)} for m in meses], **(extra_serie or {})}],
    }
    guardar_json(DATA / f"{nombre}.json", obj)
    print(f"{nombre}: {len(meses)} meses, de {meses[0]} a {meses[-1]}")
