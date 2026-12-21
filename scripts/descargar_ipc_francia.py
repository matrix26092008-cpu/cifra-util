#!/usr/bin/env python3
"""Francia (INSEE): IPC «Ensemble des ménages - France - Ensemble» (COICOP 00), base 2025 = 100, serie 011814630 -> data/ipc_francia.json.

Fuente: INSEE, Banque de données macroéconomiques (BDM), servicio SDMX abierto (sin cuenta ni clave):
https://bdm.insee.fr/series/sdmx/data/SERIES_BDM/011814630 . La serie base 2025 incluye todo el histórico reenlazado (desde 1996-01); se guarda desde 2000-01.
Uso: .venv/bin/python scripts/descargar_ipc_francia.py
"""
from __future__ import annotations

import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun_ipc import INICIO, guardar, pedir, sha  # noqa: E402

IDBANK = "011814630"
URL = f"https://bdm.insee.fr/series/sdmx/data/SERIES_BDM/{IDBANK}"
URL_PAGINA = f"https://www.insee.fr/fr/statistiques/serie/{IDBANK}"


def main() -> int:
    crudo = pedir(URL)
    raiz = ET.fromstring(crudo)
    series = [e for e in raiz.iter() if e.tag.endswith("Series")]
    if len(series) != 1 or series[0].get("IDBANK") != IDBANK or series[0].get("FREQ") != "M":
        raise SystemExit("La respuesta del INSEE no es la serie mensual esperada")
    titulo = series[0].get("TITLE_FR", "")
    if "Base 2025" not in titulo or "Ensemble des ménages - France - " not in titulo or "00 - Ensemble" not in titulo:
        raise SystemExit(f"Título inesperado de la serie: {titulo}")
    idx = {}
    for o in series[0]:
        if o.tag.endswith("Obs") and re.fullmatch(r"\d{4}-\d{2}", o.get("TIME_PERIOD", "")) and o.get("OBS_VALUE"):
            idx[o.get("TIME_PERIOD")] = float(o.get("OBS_VALUE"))
    idx = {k: v for k, v in idx.items() if k >= INICIO}
    guardar(
        "ipc_francia", idx,
        descripcion="IPC de Francia (Indice des prix à la consommation, ensemble des ménages, France entière), índice general mensual, base 2025 = 100 (INSEE).",
        unidad="índice (2025 = 100)", moneda="EUR",
        notas=[
            f"INSEE, BDM, serie {IDBANK}: «{titulo}».",
            "Se actualiza una cantidad entre dos meses multiplicándola por el cociente de los índices de ambos meses.",
            "El INSEE publica el IPC de cada mes a mediados del mes siguiente; el último mes es el último publicado en la fecha de descarga. La serie de base 2025 reenlaza todo el histórico.",
        ],
        serie_id="ipc_ensemble_france_base2025", serie_nombre=titulo, decimales=2,
        fuente={
            "organismo": "Institut national de la statistique et des études économiques (INSEE)",
            "operacion": "Indice des prix à la consommation (IPC), base 2025",
            "serie": IDBANK, "url": URL, "url_pagina": URL_PAGINA,
            "licencia": "https://www.insee.fr/fr/information/2008466",
            "licencia_nombre": "INSEE, mentions légales: Licence Ouverte 2.0 (Etalab): réutilisation libre en citant l'INSEE comme source",
            "cita": f"Source : Insee, indice des prix à la consommation, base 2025 (série {IDBANK})",
            "ultima_actualizacion_fuente": series[0].get("LAST_UPDATE") or None,
            "sha256": sha(crudo),
        })
    return 0


if __name__ == "__main__":
    sys.exit(main())
