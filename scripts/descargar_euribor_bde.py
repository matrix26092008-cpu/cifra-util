#!/usr/bin/env python3
"""Banco de España: Euríbor a 12 meses (media mensual) -> data/euribor_12m_bde.json.

Fuente: Banco de España, Boletín Estadístico, capítulo 19 «Tipos de interés» (tabla BE_19_1), serie D_1NBAF472
(alias BE_19_1.5) «Tipos de interés. UEM. Mercado monetario. Euríbor. A 12 meses», porcentaje, frecuencia mensual
(media del mes). El BdE la publica con origen EMMI (European Money Markets Institute), que es quien calcula el Euríbor.
Uso: .venv/bin/python scripts/descargar_euribor_bde.py
Sin claves ni cuentas. Máximo 3 intentos de descarga.
"""
from __future__ import annotations

import csv
import hashlib
import io
import sys
import time
import urllib.request
from pathlib import Path
from urllib.parse import urlparse

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun import DATA, guardar_json  # noqa: E402
from comun_intl import ahora  # noqa: E402

HOST = "www.bde.es"
URL = "https://www.bde.es/webbe/es/estadisticas/compartido/datos/csv/be1901.csv"
URL_PAGINA = "https://www.bde.es/webbe/es/estadisticas/temas/tipos-interes.html"
URL_LICENCIA = "https://www.bde.es/wbe/es/pie/aviso-legal/"
COD_SERIE, ALIAS = "D_1NBAF472", "BE_19_1.5"
MESES = {"ENE": 1, "FEB": 2, "MAR": 3, "ABR": 4, "MAY": 5, "JUN": 6, "JUL": 7, "AGO": 8, "SEP": 9, "OCT": 10, "NOV": 11, "DIC": 12}
UA = "CifraUtil-datos/1.0 (descarga de estadisticas oficiales; sitio de calculadoras)"


def bajar() -> bytes:
    if urlparse(URL).hostname != HOST:
        raise RuntimeError("Dominio no permitido")
    ultimo = None
    for intento in range(1, 4):
        try:
            with urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": UA}), timeout=120) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001
            ultimo = e
            time.sleep(2 * intento)
    raise RuntimeError(f"No se pudo descargar {URL}: {ultimo}")


def main() -> int:
    crudo = bajar()
    filas = list(csv.reader(io.StringIO(crudo.decode("latin-1"))))
    cab = filas[0]
    if COD_SERIE not in cab:
        raise SystemExit(f"No está la serie {COD_SERIE} en el CSV del Banco de España")
    k = cab.index(COD_SERIE)
    descripcion = filas[3][k]
    if "ur" not in descripcion or "12 meses" not in descripcion or filas[2][k] != ALIAS or filas[5][k] != "MENSUAL":
        raise SystemExit(f"La columna {COD_SERIE} no es el Euríbor a 12 meses mensual: {descripcion!r}")
    obs = []
    for f in filas[6:]:
        if len(f) <= k or " " not in f[0]:
            continue
        m, a = f[0].split()
        if m not in MESES or not a.isdigit() or f[k] in ("_", ""):
            continue
        obs.append({"periodo": f"{a}-{MESES[m]:02d}", "valor": float(f[k])})
    obs.sort(key=lambda o: o["periodo"])
    ordinal = lambda p: int(p[:4]) * 12 + int(p[5:]) - 1  # noqa: E731
    if [ordinal(o["periodo"]) for o in obs] != list(range(ordinal(obs[0]["periodo"]), ordinal(obs[-1]["periodo"]) + 1)):
        raise SystemExit("La serie del Euríbor tiene meses salteados")
    d = {
        "dataset": "euribor_12m_bde",
        "descripcion": "Euríbor a 12 meses, media mensual (Banco de España, origen EMMI).",
        "unidad": "porcentaje anual (%)",
        "moneda": "n/a",
        "primer_periodo": obs[0]["periodo"],
        "ultimo_periodo": obs[-1]["periodo"],
        "notas_metodologicas": [
            "Serie D_1NBAF472 (BE_19_1.5) del Boletín Estadístico del Banco de España: «Tipos de interés. UEM. Mercado monetario. Euríbor. A 12 meses», media mensual en porcentaje.",
            "El Euríbor lo calcula EMMI (European Money Markets Institute); el Banco de España lo difunde. Es un valor del mercado, no una oferta de ninguna entidad.",
            "El último mes es el último publicado en la fecha de descarga; los valores recientes pueden revisarse.",
        ],
        "series": [{
            "id": "euribor_12m",
            "nombre": "Tipos de interés. UEM. Mercado monetario. Euríbor. A 12 meses",
            "fuente": {
                "organismo": "Banco de España (datos de EMMI, European Money Markets Institute)",
                "estadistica": "Boletín Estadístico, capítulo 19 Tipos de interés, tabla BE_19_1",
                "serie": COD_SERIE,
                "alias": ALIAS,
                "url": URL,
                "url_pagina": URL_PAGINA,
                "licencia": URL_LICENCIA,
                "licencia_nombre": "Aviso legal del Banco de España: reutilización citando la fuente",
                "cita": "Fuente: Banco de España, Boletín Estadístico, Euríbor a 12 meses (origen: EMMI)",
                "fecha_descarga": ahora()[:10],
                "sha256": hashlib.sha256(crudo).hexdigest(),
            },
            "observaciones": obs,
        }],
    }
    guardar_json(DATA / "euribor_12m_bde.json", d)
    print(obs[0], obs[-1], len(obs))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
