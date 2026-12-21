"""Utilidades compartidas por los scripts scripts/descargar_intl_*.py (EE. UU., Alemania, Francia, Italia, BCE).

Solo biblioteca estándar. Sin bucles infinitos: máximo MAX_INTENTOS por descarga.
Las descargas brutas van a data/raw/intl/ (ignorado por git; solo se versiona el agregado en data/).
"""
from __future__ import annotations

import datetime as dt
import hashlib
import sys
import time
import urllib.request
from pathlib import Path
from urllib.parse import urlparse

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun import DATA, RAW, guardar_json  # noqa: E402,F401

RAW_INTL = RAW / "intl"
UA = "CifraUtil-datos/1.0 (descarga de estadisticas oficiales; sitio de calculadoras)"
MAX_INTENTOS = 3

# Dominios oficiales admitidos para descargas internacionales (organismos públicos y bancos centrales).
DOMINIOS_INTL = {
    "www2.census.gov", "www.census.gov", "api.census.gov",
    "files.data.gouv.fr", "www.data.gouv.fr", "geo.api.gouv.fr", "www.etalab.gouv.fr", "www.impots.gouv.fr",
    "data-api.ecb.europa.eu", "data.ecb.europa.eu", "www.ecb.europa.eu",
    "ec.europa.eu", "eurostat.ec.europa.eu", "api.rest.eurostat.ec.europa.eu",
    "www.destatis.de", "www-genesis.destatis.de",
    "www.istat.it", "esploradati.istat.it", "www.bancaditalia.it",
    "www.bde.es", "www.bls.gov", "api.bls.gov", "www.fhfa.gov", "www.federalreserve.gov",
    "www.who.int", "cdn.who.int",
    "www.ons.gov.uk", "www.insee.fr", "bdm.insee.fr", "data.bls.gov",
}


def ahora() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def bajar(url: str, destino: Path, forzar: bool = False, cabeceras: dict | None = None,
          max_edad_horas: float | None = None) -> dict:
    """Descarga url -> destino (con caché en disco). Devuelve {sha256, last_modified, bytes, fecha_descarga}.
    Con max_edad_horas, la caché solo se reutiliza si es más reciente que ese plazo (aunque forzar sea True)."""
    host = urlparse(url).hostname
    if host not in DOMINIOS_INTL:
        raise RuntimeError(f"Dominio no permitido: {host}")
    destino.parent.mkdir(parents=True, exist_ok=True)
    meta_p = destino.with_suffix(destino.suffix + ".meta.json")
    if destino.exists() and meta_p.exists() and (not forzar or max_edad_horas is not None):
        import json
        if max_edad_horas is None or (time.time() - meta_p.stat().st_mtime) < max_edad_horas * 3600:
            return json.loads(meta_p.read_text(encoding="utf-8"))
    ultimo = None
    for intento in range(1, MAX_INTENTOS + 1):
        try:
            h = {"User-Agent": UA}
            h.update(cabeceras or {})
            req = urllib.request.Request(url, headers=h)
            sha = hashlib.sha256()
            n = 0
            with urllib.request.urlopen(req, timeout=120) as r, open(destino, "wb") as f:
                if r.status != 200:
                    raise RuntimeError(f"HTTP {r.status}")
                lm = r.headers.get("Last-Modified")
                while True:
                    b = r.read(1 << 20)
                    if not b:
                        break
                    f.write(b)
                    sha.update(b)
                    n += len(b)
            meta = {"sha256": sha.hexdigest(), "last_modified": lm, "bytes": n, "fecha_descarga": ahora()}
            guardar_json(meta_p, meta)
            return meta
        except Exception as e:  # noqa: BLE001
            ultimo = e
            time.sleep(2 * intento)
    raise RuntimeError(f"No se pudo descargar {url}: {ultimo}")
