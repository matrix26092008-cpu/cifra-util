#!/usr/bin/env python3
"""Reino Unido (ONS): CPI Index 00 All items, 2015 = 100 (serie D7BT, conjunto MM23) -> data/ipc_reino_unido.json.

Fuente: Office for National Statistics, serie temporal D7BT «CPI INDEX 00: ALL ITEMS 2015=100» en formato CSV (sin cuenta ni clave;
Open Government Licence v3.0). El CSV mezcla años, trimestres y meses: se usan solo las filas mensuales «AAAA MES». Desde 2000-01.
Uso: .venv/bin/python scripts/descargar_ipc_reino_unido.py
"""
from __future__ import annotations

import csv
import io
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun_ipc import INICIO, guardar, pedir, sha  # noqa: E402

URL = "https://www.ons.gov.uk/generator?format=csv&uri=/economy/inflationandpriceindices/timeseries/d7bt/mm23"
URL_PAGINA = "https://www.ons.gov.uk/economy/inflationandpriceindices/timeseries/d7bt/mm23"
MES = {m: i for i, m in enumerate("JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split(), 1)}


def main() -> int:
    crudo = pedir(URL)
    filas = list(csv.reader(io.StringIO(crudo.decode("utf-8-sig"))))
    cab = {f[0]: f[1] for f in filas[:8] if len(f) > 1}
    if cab.get("CDID") != "D7BT" or cab.get("Title") != "CPI INDEX 00: ALL ITEMS 2015=100":
        raise SystemExit(f"El CSV del ONS no es la serie D7BT: {cab}")
    idx = {}
    for f in filas:
        m = re.fullmatch(r"(\d{4}) ([A-Z]{3})", f[0]) if len(f) > 1 else None
        if m and f[1].strip():
            idx[f"{m.group(1)}-{MES[m.group(2)]:02d}"] = float(f[1])
    idx = {k: v for k, v in idx.items() if k >= INICIO}
    publicado = cab.get("Release date", "")  # dd-mm-aaaa
    iso = "-".join(reversed(publicado.split("-"))) if re.fullmatch(r"\d\d-\d\d-\d{4}", publicado) else None
    fu = {
        "organismo": "Office for National Statistics (ONS)",
        "operacion": "Consumer Price Inflation: CPI Index 00 All items (2015 = 100)",
        "serie": "D7BT (conjunto de datos MM23)", "url": URL, "url_pagina": URL_PAGINA,
        "licencia": "https://www.ons.gov.uk/help/termsandconditions",
        "licencia_nombre": "Open Government Licence v3.0 (ONS): reutilización citando al ONS como fuente",
        "cita": "Source: Office for National Statistics, CPI INDEX 00: ALL ITEMS 2015=100 (D7BT), licensed under the Open Government Licence v3.0",
        "nota_actualizacion": "«ultima_actualizacion_fuente» es la «Release date» que indica el propio CSV del ONS.",
        "sha256": sha(crudo),
    }
    if iso:
        fu["ultima_actualizacion_fuente"] = iso
    guardar(
        "ipc_reino_unido", idx,
        descripcion="IPC (CPI) del Reino Unido, índice general mensual, 2015 = 100 (ONS).",
        unidad="índice (2015 = 100)", moneda="GBP",
        notas=[
            "Serie ONS D7BT «CPI INDEX 00: ALL ITEMS 2015=100» (Consumer Price Inflation, conjunto MM23).",
            "Se actualiza una cantidad entre dos meses multiplicándola por el cociente de los índices de ambos meses.",
            "El ONS publica el IPC de cada mes a mediados del mes siguiente; el último mes es el último publicado en la fecha de descarga. El ONS da los índices con un decimal.",
        ],
        serie_id="cpi_all_items_d7bt", serie_nombre="CPI INDEX 00: ALL ITEMS 2015=100", fuente=fu, decimales=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
