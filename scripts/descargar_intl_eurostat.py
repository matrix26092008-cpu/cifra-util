#!/usr/bin/env python3
"""Eurostat (oficial UE): índice de precios de vivienda (HPI) e inflación armonizada (IPCA/HICP) de DE, FR, IT, ES.

  - prc_hpi_q  «House price index (2015 = 100) - quarterly data», total de compras (nuevas + existentes).
    SOLO ÍNDICE (no hay precios en euros). Es la serie que Eurostat recibe de Destatis, INSEE, ISTAT e INE.
  - prc_hicp_minr / prc_hicp_ainr  IPCA (ECOICOP v2), total: tasa de variación anual (mensual y media anual).
API pública de Eurostat sin clave. Uso: .venv/bin/python scripts/descargar_intl_eurostat.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun_intl import DATA, RAW_INTL, bajar, guardar_json  # noqa: E402

API = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/"
PAGINA = "https://ec.europa.eu/eurostat/databrowser/view/{ds}/default/table"
LICENCIA = "https://ec.europa.eu/eurostat/web/main/about/policies/copyright"
LIC_TXT = "Política de copyright de Eurostat: reutilización libre (Decisión 2011/833/UE de la Comisión) citando la fuente"
PAISES = {"DE": "Alemania", "FR": "Francia", "IT": "Italia", "ES": "España"}


def periodo(t: str) -> str:
    """'2026-Q2' -> '2026T2'; '2026-11' y '2025' se dejan igual."""
    return t.replace("-Q", "T") if "-Q" in t else t


def consulta(ds: str, params: str, geo: str):
    url = f"{API}{ds}?format=JSON&lang=EN&geo={geo}&{params}"
    ruta = RAW_INTL / "eurostat" / f"{ds}_{geo}_{params.replace("&", "_").replace("=", "-")}.json"
    meta = bajar(url, ruta, forzar=True)
    d = json.loads(ruta.read_text(encoding="utf-8"))
    tiempos = list(d["dimension"]["time"]["category"]["index"])
    if any(s != 1 for k, s in zip(d["id"], d["size"]) if k != "time"):
        raise RuntimeError(f"Consulta ambigua en {ds}: {d['size']}")
    obs = []
    for i, t in enumerate(tiempos):
        v = d["value"].get(str(i))
        if v is None:
            continue
        o = {"periodo": periodo(t), "valor": v}
        st = d.get("status", {}).get(str(i))
        if st:
            o["estado"] = st  # p = provisional, e = estimado
        obs.append(o)
    return url, d, meta, obs


def fuente(ds, url, d, meta):
    return {
        "organismo": "Eurostat (Comisión Europea)",
        "estadistica": f"{ds}: {d['label']}",
        "url": url, "url_pagina": PAGINA.format(ds=ds),
        "licencia": LICENCIA, "licencia_nombre": LIC_TXT,
        "cita": "Source: Eurostat (" + ds + ")",
        "fecha_descarga": meta["fecha_descarga"][:10],
        "ultima_actualizacion_fuente": d.get("updated"),
        "sha256": meta["sha256"],
    }


def main() -> int:
    hpi = []
    for g, nombre in PAISES.items():
        s = {"zona": g, "pais": nombre}
        for clave, unidad in (("indice", "I15_Q"), ("variacion_anual", "RCH_A")):
            url, d, meta, obs = consulta("prc_hpi_q", f"purchase=TOTAL&unit={unidad}&sinceTimePeriod=2015-Q1", g)
            s[clave] = {"unidad": d["dimension"]["unit"]["category"]["label"][unidad], "fuente": fuente("prc_hpi_q", url, d, meta),
                        "observaciones": obs}
        hpi.append(s)
    guardar_json(DATA / "intl_eurostat_indice_precios_vivienda.json", {
        "dataset": "intl_eurostat_indice_precios_vivienda",
        "descripcion": "Índice de precios de la vivienda (Eurostat HPI, 2015=100) y su variación anual, trimestral, DE/FR/IT/ES.",
        "unidad": "índice 2015=100 / porcentaje", "moneda": "n/a (índice)",
        "notas_metodologicas": [
            "SOLO ÍNDICE: mide la evolución de los precios de la vivienda (nueva y existente) y NO da precios en euros ni por zona.",
            "Cada país lo calcula su instituto estadístico nacional y Eurostat lo armoniza; los últimos trimestres son provisionales (estado 'p').",
            "Variación anual = tasa de variación respecto al mismo trimestre del año anterior, publicada por Eurostat (unidad RCH_A).",
        ],
        "series": hpi,
    })

    ipca = []
    for g, nombre in PAISES.items():
        u1, d1, m1, o1 = consulta("prc_hicp_minr", "coicop18=TOTAL&unit=RCH_A&lastTimePeriod=24", g)
        u2, d2, m2, o2 = consulta("prc_hicp_ainr", "coicop18=TOTAL&unit=RCH_A_AVG&sinceTimePeriod=2015", g)
        ipca.append({"zona": g, "pais": nombre,
                     "mensual_tasa_anual": {"fuente": fuente("prc_hicp_minr", u1, d1, m1), "observaciones": o1},
                     "anual_media": {"fuente": fuente("prc_hicp_ainr", u2, d2, m2), "observaciones": o2}})
    guardar_json(DATA / "intl_eurostat_ipca.json", {
        "dataset": "intl_eurostat_ipca",
        "descripcion": "Inflación oficial armonizada (IPCA/HICP, total): tasa anual mensual (24 meses) y media anual, DE/FR/IT/ES.",
        "unidad": "porcentaje (tasa de variación anual)", "moneda": "n/a",
        "notas_metodologicas": [
            "IPCA = índice de precios de consumo armonizado de Eurostat, agregado total, clasificación ECOICOP v2.",
            "mensual_tasa_anual: variación del índice del mes respecto al mismo mes del año anterior. anual_media: variación de la media anual respecto a la del año anterior.",
            "estado 'p' = provisional, 'e' = estimado.",
        ],
        "series": ipca,
    })
    for s in hpi:
        print(s["zona"], s["indice"]["observaciones"][-1], s["variacion_anual"]["observaciones"][-1])
    for s in ipca:
        print(s["zona"], s["mensual_tasa_anual"]["observaciones"][-1], s["anual_media"]["observaciones"][-1])
    return 0


if __name__ == "__main__":
    sys.exit(main())
