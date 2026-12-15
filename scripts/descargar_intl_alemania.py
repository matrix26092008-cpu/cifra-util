#!/usr/bin/env python3
"""Alemania (Destatis): índices de precios de vivienda por tipo de distrito (Kreistypen). SOLO ÍNDICES, no euros.

Fuente: Statistisches Bundesamt, «Preisindizes für Wohnimmobilien: Vierteljahresergebnisse nach Kreistypen und
Revisionsdifferenzen» (Statistischer Bericht, EVAS 61262), Excel descargable sin registro. El enlace cambia en
cada publicación: se descubre en la página de tema de Destatis.
Tablas usadas: 61262-b01 (Eigentumswohnungen, índice 2025=100), 61262-b02 (Ein-/Zweifamilienhäuser),
61262-b03/b04 (variación anual en %).
NO se usa GENESIS-Online (exige cuenta). Destatis no publica precios en euros por zona sin GENESIS.
Uso: .venv/bin/python scripts/descargar_intl_alemania.py
"""
from __future__ import annotations

import re
import sys
import urllib.request
import warnings
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun_intl import DATA, MAX_INTENTOS, RAW_INTL, UA, bajar, guardar_json  # noqa: E402

TEMA = "https://www.destatis.de/DE/Themen/Wirtschaft/Preise/Baupreise-Immobilienpreisindex/_inhalt.html"
PAGINA = "https://www.destatis.de/DE/Themen/Wirtschaft/Preise/Baupreise-Immobilienpreisindex/Tabellen/Haeuserpreise-Bauland.html"
LICENCIA = "https://www.destatis.de/DE/Service/Impressum/_inhalt.html"
RX_LINK = re.compile(r'href="(https://www\.destatis\.de/[^"]*statistischer-bericht-wohnimmobilien-kreistypen-[^"]*\.xlsx\?__blob=publicationFile&v=\d+)"')
KREISTIPOS = [("metropolen", "Metropolen (Berlin, Hamburg, München, Köln, Frankfurt am Main, Stuttgart, Düsseldorf)"),
              ("grossstaedte", "Kreisfreie Großstädte (ohne Metropolen)"),
              ("staedtische_kreise", "Städtische Kreise"),
              ("laendliche_verdichtung", "Ländliche Kreise mit Verdichtungsansätzen"),
              ("duenn_besiedelt", "Dünn besiedelte ländliche Kreise")]
RX_Q = re.compile(r"^([1-4])\. Vierteljahr (\d{4})$")


def descubrir_url() -> str:
    ultimo = None
    for i in range(1, MAX_INTENTOS + 1):
        try:
            req = urllib.request.Request(TEMA, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=60) as r:
                m = RX_LINK.search(r.read().decode("utf-8", "ignore"))
            if not m:
                raise RuntimeError("No se encontró el enlace al Excel de Kreistypen en la página de Destatis")
            return m.group(1).replace("&amp;", "&")
        except Exception as e:  # noqa: BLE001
            ultimo = e
    raise RuntimeError(f"No se pudo localizar el Excel de Destatis: {ultimo}")


def leer_tabla(ws):
    out = {k: [] for k, _ in KREISTIPOS}
    for fila in ws.iter_rows(values_only=True):
        m = RX_Q.match(str(fila[0] or "").strip())
        if not m:
            continue
        p = f"{m.group(2)}T{m.group(1)}"
        for i, (k, _) in enumerate(KREISTIPOS):
            v = fila[1 + i]
            if isinstance(v, (int, float)) and not isinstance(v, bool):
                out[k].append({"periodo": p, "valor": float(v)})
    return out


def main() -> int:
    import openpyxl
    warnings.simplefilter("ignore")
    url = descubrir_url()
    ruta = RAW_INTL / "alemania" / "destatis_kreistypen.xlsx"
    meta = bajar(url, ruta, forzar=True)
    wb = openpyxl.load_workbook(ruta, data_only=True)
    titulo = " ".join(str(c) for r in wb["Titel"].iter_rows(values_only=True) for c in r if c)
    publicado = re.search(r"Erschienen am\s+(.+?)(?:\s+Informationen|$)", titulo.replace("\xa0", " "))
    tablas = {"eigentumswohnungen": ("61262-b01", "61262-b03"), "ein_zweifamilienhaeuser": ("61262-b02", "61262-b04")}
    fuente = {
        "organismo": "Statistisches Bundesamt (Destatis)",
        "estadistica": "Preisindizes für Wohnimmobilien: Vierteljahresergebnisse nach Kreistypen (Statistischer Bericht 61262)",
        "url": url, "url_pagina": PAGINA, "licencia": LICENCIA,
        "licencia_nombre": "© Destatis: reproducción y difusión, también parcial, permitidas citando la fuente (Impressum del informe)",
        "cita": "Quelle: Statistisches Bundesamt (Destatis), Preisindizes für Wohnimmobilien",
        "fecha_descarga": meta["fecha_descarga"][:10],
        "publicado_por_la_fuente": publicado.group(1) if publicado else None,
        "sha256": meta["sha256"],
    }
    series = []
    for tipo, (t_idx, t_var) in tablas.items():
        idx, var = leer_tabla(wb[t_idx]), leer_tabla(wb[t_var])
        for k, nombre in KREISTIPOS:
            series.append({"zona": k, "nombre": nombre, "tipo_vivienda": tipo,
                           "indice": idx[k], "variacion_anual_pct": var[k]})
    guardar_json(DATA / "intl_alemania_indice_precios_vivienda_kreistypen.json", {
        "dataset": "intl_alemania_indice_precios_vivienda_kreistypen",
        "descripcion": "Alemania: índices de precios de vivienda (Eigentumswohnungen y Ein-/Zweifamilienhäuser) por tipo de distrito, trimestral.",
        "unidad": "índice 2025=100 (indice) y porcentaje (variacion_anual_pct)", "moneda": "n/a (índice)",
        "notas_metodologicas": [
            "SOLO ÍNDICES: Destatis publica sin registro la evolución de precios por tipo de distrito, NO precios en euros por región.",
            "Base 2025=100. Resultados desde el 1.er trimestre de 2026 provisionales. Tipos de distrito según BBSR (estado 2024).",
            "Población: precios de todas las Eigentumswohnungen y Ein-/Zweifamilienhäuser vendidos como edificio + terreno (Häuserpreisindex), sean o no de uso propio.",
            "No es un precio medio ni mediano: sirve para comparar la evolución entre tipos de zona (p. ej. 'cuánto ha subido en 5 años'), no para saber cuánto cuesta una casa.",
        ],
        "fuente": fuente,
        "series": series,
    })
    for s in series[:1] + series[5:6]:
        print(s["zona"], s["tipo_vivienda"], s["indice"][-1], s["variacion_anual_pct"][-1])
    return 0


if __name__ == "__main__":
    sys.exit(main())
