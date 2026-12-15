#!/usr/bin/env python3
"""EE. UU. (BLS): CPI-U, todos los artículos, media urbana de EE. UU., sin ajuste estacional (serie CUUR0000SA0).

API pública v1 del BLS (sin clave ni registro; hasta 3 años por consulta y 25 consultas/día por IP).
Se guardan los índices oficiales mensuales (1982-84=100) y, como CÁLCULO PROPIO, la variación a 12 meses
(últimos 24 meses) y la variación de la media anual (años completos), calculadas sobre esos índices.
Uso: .venv/bin/python scripts/descargar_intl_bls.py
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun_intl import DATA, RAW_INTL, bajar, guardar_json  # noqa: E402

SERIE = "CUUR0000SA0"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--anios", type=int, default=3, help="años a pedir (3 = una consulta; más años = una consulta por cada 3)")
    a = ap.parse_args()
    fin = dt.date.today().year
    ini = fin - a.anios + 1
    # La API v1 devuelve como máximo 3 años por consulta: se pide en tramos de 3 años (límite 25 consultas/día por IP: si se agota, el BLS responde 'daily threshold' y el script aborta sin tocar data/).
    idx, urls, shas = {}, [], []
    for y0 in range(ini, fin + 1, 3):
        y1 = min(y0 + 2, fin)
        url = f"https://api.bls.gov/publicAPI/v1/timeseries/data/{SERIE}?startyear={y0}&endyear={y1}"
        ruta = RAW_INTL / "eeuu" / f"bls_{SERIE}_{y0}_{y1}.json"
        meta = bajar(url, ruta, forzar=True, max_edad_horas=20)  # no gastar cuota diaria del BLS si ya hay descarga reciente
        urls.append(url)
        shas.append(meta["sha256"])
        j = json.loads(ruta.read_text(encoding="utf-8"))
        if j.get("status") != "REQUEST_SUCCEEDED":
            ruta.unlink()
            ruta.with_suffix(ruta.suffix + ".meta.json").unlink(missing_ok=True)  # no cachear respuestas de error
            raise RuntimeError(f"BLS: {j.get('message')}")
        for o in j["Results"]["series"][0]["data"]:
            if o["period"].startswith("M") and o["period"] != "M13" and o["value"].strip() not in ("-", ""):  # '-' = mes sin dato publicado
                idx[f"{o['year']}-{o['period'][1:]}"] = float(o["value"])
    meses = sorted(idx)
    obs = [{"periodo": m, "indice": idx[m]} for m in meses if m >= f"{ini}-01"]
    var12 = []
    for m in meses[-24:]:
        a, mm = m.split("-")
        prev = f"{int(a) - 1}-{mm}"
        if prev in idx:
            var12.append({"periodo": m, "valor": round((idx[m] / idx[prev] - 1) * 100, 1)})
    medias = {}
    for a in range(ini, fin + 1):
        ms = [idx.get(f"{a}-{k:02d}") for k in range(1, 13)]
        if all(v is not None for v in ms):
            medias[a] = sum(ms) / 12
    anual = [{"periodo": str(a), "valor": round((medias[a] / medias[a - 1] - 1) * 100, 1)}
             for a in sorted(medias) if a - 1 in medias]
    fuente = {
        "organismo": "U.S. Bureau of Labor Statistics (BLS)",
        "estadistica": "Consumer Price Index for All Urban Consumers (CPI-U), U.S. city average, All items, not seasonally adjusted (CUUR0000SA0)",
        "url": urls[0], "urls_tramos": urls, "url_pagina": "https://www.bls.gov/cpi/",
        "licencia": "https://www.bls.gov/opub/copyright-information.htm",
        "licencia_nombre": "Información del BLS de dominio público; se puede reutilizar citando la fuente",
        "cita": "Source: U.S. Bureau of Labor Statistics, CPI-U (CUUR0000SA0)",
        "fecha_descarga": meta["fecha_descarga"][:10], "sha256_tramos": shas,
    }
    guardar_json(DATA / "intl_eeuu_ipc.json", {
        "dataset": "intl_eeuu_ipc",
        "descripcion": "EE. UU.: IPC (CPI-U, todos los artículos), índice mensual y variación anual.",
        "unidad": "índice 1982-84=100 (indice); porcentaje (variaciones)", "moneda": "USD",
        "notas_metodologicas": [
            "Índices mensuales (indice) tal como los publica el BLS, sin ajuste estacional. Los últimos valores pueden revisarse.",
            "variacion_12_meses y variacion_media_anual son CÁLCULO PROPIO sobre los índices oficiales (índice del mes / índice del mismo mes del año anterior - 1; media anual de 12 meses / media del año anterior - 1), redondeado a 0,1; coinciden con las tasas que publica el BLS.",
            "Media anual solo para años completos (12 meses disponibles); los meses que el BLS no publicó (valor '-') se omiten y no se interpolan, por lo que algún año puede quedar sin media anual o sin variación a 12 meses.",
        ],
        "fuente": fuente,
        "serie": {"id": SERIE, "indice_mensual": obs,
                  "variacion_12_meses": var12, "variacion_media_anual": anual},
    })
    print(obs[-1], var12[-1], anual[-3:])
    return 0


if __name__ == "__main__":
    sys.exit(main())
