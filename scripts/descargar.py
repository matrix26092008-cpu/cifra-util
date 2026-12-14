#!/usr/bin/env python3
"""Descarga los ficheros oficiales listados en fuentes/fuentes.json a data/raw/.

- Solo descarga de los dominios de 'dominios_permitidos' (nada de portales inmobiliarios).
- Guarda en data/raw/manifest.json: url, fecha de descarga, cabecera Last-Modified y sha256.
- Sin bucles de reintento infinitos: como máximo 3 intentos por fichero.

Uso:  .venv/bin/python scripts/descargar.py [--solo ID ...]
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import sys
import time
import urllib.request
from email.utils import parsedate_to_datetime
from urllib.parse import urlparse

sys.path.insert(0, __import__("os").path.dirname(__file__))
from comun import RAW, guardar_json, manifest, registro_fuentes  # noqa: E402

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130 Safari/537.36"
MAX_INTENTOS = 3


def bajar(url: str) -> tuple[bytes, str | None]:
    ultimo_error = None
    for intento in range(1, MAX_INTENTOS + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=60) as r:
                if r.status != 200:
                    raise RuntimeError(f"HTTP {r.status}")
                return r.read(), r.headers.get("Last-Modified")
        except Exception as e:  # noqa: BLE001
            ultimo_error = e
            time.sleep(2 * intento)
    raise RuntimeError(f"No se pudo descargar {url}: {ultimo_error}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--solo", nargs="*", help="ids de fuentes a descargar")
    args = ap.parse_args()

    reg = registro_fuentes()
    permitidos = set(reg["dominios_permitidos"])
    man = manifest()
    RAW.mkdir(parents=True, exist_ok=True)
    errores = 0
    for f in reg["fuentes"]:
        if args.solo and f["id"] not in args.solo:
            continue
        host = urlparse(f["url"]).hostname
        if host not in permitidos:
            print(f"[RECHAZADO] {f['id']}: dominio no permitido {host}")
            errores += 1
            continue
        try:
            contenido, last_mod = bajar(f["url"])
        except RuntimeError as e:
            print(f"[ERROR] {e}")
            errores += 1
            continue
        (RAW / f["fichero"]).write_bytes(contenido)
        lm_iso = None
        if last_mod:
            try:
                lm_iso = parsedate_to_datetime(last_mod).astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
            except (TypeError, ValueError):
                lm_iso = last_mod
        ahora_iso = dt.datetime.now(dt.timezone.utc)
        if lm_iso and lm_iso.endswith("Z"):
            lm_dt = dt.datetime.strptime(lm_iso, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc)
            if abs((ahora_iso - lm_dt).total_seconds()) < 300:
                lm_iso = None  # servidor dinámico (p. ej. API del INE): la cabecera es la hora de la petición, no informa
        man[f["fichero"]] = {
            "fuente_id": f["id"],
            "url": f["url"],
            "fecha_descarga": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "last_modified": lm_iso,
            "bytes": len(contenido),
            "sha256": hashlib.sha256(contenido).hexdigest(),
        }
        print(f"[OK] {f['id']:<18} {len(contenido):>9} B  Last-Modified={lm_iso}")
    guardar_json(RAW / "manifest.json", dict(sorted(man.items())))
    return 1 if errores else 0


if __name__ == "__main__":
    sys.exit(main())
