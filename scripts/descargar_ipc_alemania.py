#!/usr/bin/env python3
"""Alemania (Destatis): Verbraucherpreisindex (VPI) Deutschland, Gesamtindex, 2020 = 100 -> data/ipc_alemania.json.

GENESIS-Online exige cuenta para descargar por API, así que se usan dos ficheros abiertos del propio Destatis (misma serie, base 2020 = 100):
  1. «Statistischer Bericht: Verbraucherpreisindex für Deutschland – Lange Reihen ab 1948» (xlsx, hoja csv-611xx-03; última edición, hasta
     junio de 2025): meses desde 2000-01 hasta junio de 2025.
  2. Página «Gesamtindex und 12 Abteilungen» (destatis.de, tabla mensual del VPI, una fila por mes desde enero de 2021 hasta el último mes).
Donde se solapan (2021-01 a 2025-06) deben coincidir; si no, el script aborta. Para los meses solapados se usa la página.
Uso: .venv/bin/python scripts/descargar_ipc_alemania.py
"""
from __future__ import annotations

import html
import io
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun_ipc import INICIO, guardar, pedir, sha  # noqa: E402

BASE = "https://www.destatis.de/DE/Themen/Wirtschaft/Preise/Verbraucherpreisindex/"
URL_XLSX = BASE + "Publikationen/Downloads-Verbraucherpreise/statistischer-bericht-verbraucherpreisindex-lange-reihen-5611103.xlsx?__blob=publicationFile&v=29"
URL_TABLA = BASE + "Tabellen/Verbraucherpreise-12Kategorien.html"
URL_PAGINA = BASE + "_inhalt.html"
MESES = {m: i for i, m in enumerate("Januar Februar März April Mai Juni Juli August September Oktober November Dezember".split(), 1)}
ABREV = {"Jan": 1, "Feb": 2, "Mär": 3, "Apr": 4, "Mai": 5, "Jun": 6, "Jul": 7, "Aug": 8, "Sep": 9, "Okt": 10, "Nov": 11, "Dez": 12}


def desde_xlsx(crudo: bytes) -> dict[str, float]:
    import openpyxl
    ws = openpyxl.load_workbook(io.BytesIO(crudo), read_only=True, data_only=True)["csv-611xx-03"]
    idx = {}
    for f in ws.iter_rows(min_row=2, values_only=True):
        if f[1] == "Deutschland" and f[2] == "Verbraucherpreisindex" and f[3] == "Verbraucherpreisindex" and f[4] == "2020=100" \
                and isinstance(f[7], (int, float)) and f[6] in MESES:
            idx[f"{f[5]}-{MESES[f[6]]:02d}"] = float(f[7])
    return idx


def desde_pagina(crudo: bytes) -> dict[str, float]:
    t = crudo.decode("utf-8")
    tabla = re.search(r"<table.*?</table>", t, re.S).group(0)  # la primera tabla: índices mensuales (2020 = 100), Gesamtindex en la 1.ª columna de datos
    idx, anio = {}, None
    for fila in re.findall(r"<tr.*?</tr>", tabla, re.S):
        c = [re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x))).strip() for x in re.findall(r"<t[hd].*?</t[hd]>", fila, re.S)]
        if c and re.fullmatch(r"\d{4}", c[0]):
            anio, c = c[0], c[1:]
        if len(c) >= 2 and c[0] in ABREV and anio and re.fullmatch(r"\d+,\d", c[1]):
            idx[f"{anio}-{ABREV[c[0]]:02d}"] = float(c[1].replace(",", "."))
    return idx


def main() -> int:
    x, p = pedir(URL_XLSX), pedir(URL_TABLA)
    a, b = desde_xlsx(x), desde_pagina(p)
    if len(b) < 60 or min(b) != "2021-01":
        raise SystemExit(f"La tabla de la web de Destatis no tiene la forma esperada ({len(b)} meses desde {min(b, default=None)})")
    stand = re.search(r"Stand(?:&nbsp;|\s)+(\d{1,2})\.\s*([A-Za-zä]+)\s+(\d{4})", p.decode("utf-8"))
    iso = f"{stand.group(3)}-{MESES[stand.group(2)]:02d}-{int(stand.group(1)):02d}" if stand and stand.group(2) in MESES else None
    malos = [m for m in sorted(set(a) & set(b)) if abs(a[m] - b[m]) > 0.051]
    if malos or len(set(a) & set(b)) < 40:
        raise SystemExit(f"Las dos fuentes de Destatis no coinciden (o casi no se solapan): {malos[:10]}")
    idx = {**a, **b}
    idx = {k: v for k, v in idx.items() if k >= INICIO}
    guardar(
        "ipc_alemania", idx,
        descripcion="IPC (Verbraucherpreisindex, VPI) de Alemania, índice general mensual, 2020 = 100 (Destatis).",
        unidad="índice (2020 = 100)", moneda="EUR",
        notas=[
            "Destatis, Verbraucherpreisindex für Deutschland (VPI), Gesamtindex, base 2020 = 100 (revisión de base en enero de 2023).",
            "Dos ficheros abiertos de Destatis: el Statistischer Bericht «Lange Reihen» (xlsx, hasta junio de 2025) y la tabla mensual de la web (desde enero de 2021); en los 54 meses que se solapan coinciden.",
            "Se actualiza una cantidad entre dos meses multiplicándola por el cociente de los índices de ambos meses. Destatis da los índices con un decimal.",
            "Destatis publica el VPI de cada mes a finales del mes o a primeros del siguiente; el último mes es el último publicado en la fecha de descarga.",
        ],
        serie_id="vpi_gesamt_2020", serie_nombre="Verbraucherpreisindex für Deutschland, Gesamtindex (2020 = 100)",
        decimales=1,
        fuente={
            "organismo": "Statistisches Bundesamt (Destatis)",
            "operacion": "Verbraucherpreisindex (VPI), Gesamtindex, 2020 = 100",
            "serie": "Statistik 61111 (GENESIS-Online)", "url": URL_TABLA, "url_complementaria": URL_XLSX,
            "url_pagina": URL_PAGINA,
            "licencia": "https://www.destatis.de/DE/Service/Impressum/_inhalt.html",
            "licencia_nombre": "Destatis: Vervielfältigung und Verbreitung mit Quellennachweis gestattet",
            "cita": "Quelle: Statistisches Bundesamt (Destatis), Verbraucherpreisindex, 2020 = 100",
            "nota_actualizacion": "La tabla de la web indica «Stand» (fecha de publicación); se guarda como actualización de la fuente.",
            "sha256": sha(x, p),
            **({"ultima_actualizacion_fuente": iso} if iso else {}),
        })
    return 0


if __name__ == "__main__":
    sys.exit(main())
