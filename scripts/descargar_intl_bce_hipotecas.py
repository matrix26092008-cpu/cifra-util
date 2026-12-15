#!/usr/bin/env python3
"""BCE, estadísticas MIR (MFI Interest Rate Statistics): tipo de nuevos préstamos a hogares para vivienda.

Serie MIR.M.<PAIS>.B.A2C.AM.R.A.2250.EUR.N (DE, FR, IT, ES):
  Cost of borrowing for households for house purchase, new business, tipo anual acordado / tipo efectivo
  de definición restringida (AAR/NDER), media ponderada por volúmenes (indicador de coste de financiación).
API pública del BCE sin clave: https://data-api.ecb.europa.eu/service/data/MIR/<clave>
Guarda la última observación mensual y los últimos 24 meses (los que existan) por país.

Uso: .venv/bin/python scripts/descargar_intl_bce_hipotecas.py
"""
from __future__ import annotations

import csv
import io
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun_intl import DATA, RAW_INTL, ahora, bajar, guardar_json  # noqa: E402

PAISES = {"DE": "Alemania", "FR": "Francia", "IT": "Italia", "ES": "España"}
CLAVE = "M.{p}.B.A2C.AM.R.A.2250.EUR.N"
URL = "https://data-api.ecb.europa.eu/service/data/MIR/" + CLAVE + "?lastNObservations=24&format=csvdata"
URL_PAGINA = "https://data.ecb.europa.eu/data/datasets/MIR"
URL_LICENCIA = "https://www.ecb.europa.eu/services/disclaimer/html/index.en.html"


def main() -> int:
    series = []
    for p, nombre in PAISES.items():
        url = URL.format(p=p)
        ruta = RAW_INTL / f"bce_mir_{p}.csv"
        meta = bajar(url, ruta, forzar=True)
        filas = list(csv.DictReader(io.StringIO(ruta.read_text(encoding="utf-8"))))
        if not filas:
            raise RuntimeError(f"Sin datos para {p}")
        obs = []
        for f in filas:
            if f["OBS_VALUE"] == "":
                continue
            obs.append({"periodo": f["TIME_PERIOD"], "valor": float(f["OBS_VALUE"]), "estado": f.get("OBS_STATUS", "")})
        obs.sort(key=lambda o: o["periodo"])
        titulo = filas[0].get("TITLE", "")
        compl = filas[0].get("TITLE_COMPL", "")
        series.append({
            "zona": p, "pais": nombre,
            "clave_serie": f"MIR.{CLAVE.format(p=p)}",
            "descripcion_oficial": titulo, "descripcion_completa": compl,
            "ultima": obs[-1],
            "observaciones": obs,
            "fuente": {
                "organismo": "Banco Central Europeo (BCE)",
                "estadistica": "MFI Interest Rate Statistics (MIR) - Cost of borrowing for households for house purchase",
                "url": url,
                "url_pagina": URL_PAGINA,
                "licencia": URL_LICENCIA,
                "licencia_nombre": "Aviso legal y copyright del BCE: reproducción permitida citando la fuente",
                "cita": "Origen de los datos: Banco Central Europeo, estadísticas MIR",
                "fecha_descarga": meta["fecha_descarga"][:10],
                "sha256": meta["sha256"],
            },
        })
    d = {
        "dataset": "intl_bce_tipos_hipoteca",
        "descripcion": "Tipo de interés medio de los préstamos NUEVOS a hogares para adquisición de vivienda (DE, FR, IT, ES), mensual.",
        "unidad": "porcentaje anual (%)",
        "moneda": "EUR",
        "notas_metodologicas": [
            "Es el tipo anual (tipo efectivo de definición restringida, NDER) de las operaciones NUEVAS concedidas en el mes, "
            "agregado de todos los plazos de fijación inicial (media ponderada por volúmenes; indicador de coste de financiación del BCE).",
            "Es un promedio del sistema bancario del país: no incluye comisiones (no es TAE) y no es una oferta ni una cotización.",
            "Valores mensuales; los datos más recientes pueden revisarse.",
        ],
        "series": series,
    }
    guardar_json(DATA / "intl_bce_tipos_hipoteca.json", d)
    for s in series:
        print(s["zona"], s["clave_serie"], s["ultima"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
