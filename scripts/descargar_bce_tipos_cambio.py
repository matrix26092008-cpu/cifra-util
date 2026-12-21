#!/usr/bin/env python3
"""BCE: tipos de cambio de referencia del euro (euro foreign exchange reference rates) -> data/bce_tipos_cambio.json.

Fuente: Banco Central Europeo, fichero abierto «eurofxref-hist.zip» (CSV diario con todos los tipos desde 1999; sin cuenta ni clave).
Cada valor es cuántas unidades de la divisa equivalen a 1 EUR (p. ej. USD 1,0707 = 1 € son 1,0707 dólares). El BCE los publica los
días laborables hacia las 16:00 CET, tras el procedimiento de concertación entre bancos centrales (hacia las 14:10 CET), «solo con fines
informativos»: usarlos en transacciones está desaconsejado. Se guardan las divisas con tipo en la última fecha y las últimas
VENTANA fechas publicadas (suficiente para elegir un día reciente y ver la evolución).
Uso: .venv/bin/python scripts/descargar_bce_tipos_cambio.py
"""
from __future__ import annotations

import csv
import io
import re
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun_ipc import DATA, guardar_json, hoy, pedir, sha  # noqa: E402

URL = "https://www.ecb.europa.eu/stats/eurofxref/eurofxref-hist.zip"
URL_PAGINA = "https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.en.html"
URL_LICENCIA = "https://www.ecb.europa.eu/services/using-our-site/disclaimer/html/index.en.html"
VENTANA = 120  # fechas publicadas que se conservan (unos 6 meses)


def main() -> int:
    crudo = pedir(URL)
    with zipfile.ZipFile(io.BytesIO(crudo)) as z:
        texto = z.read("eurofxref-hist.csv").decode("utf-8")
    filas = list(csv.reader(io.StringIO(texto)))
    cab = [c.strip() for c in filas[0]]
    if cab[0] != "Date" or "USD" not in cab:
        raise SystemExit(f"El CSV del BCE no tiene el formato esperado: {cab[:5]}")
    cols = [(i, c) for i, c in enumerate(cab) if re.fullmatch(r"[A-Z]{3}", c)]
    cuerpo = [f for f in filas[1:] if f and re.fullmatch(r"\d{4}-\d{2}-\d{2}", f[0].strip())]
    cuerpo.sort(key=lambda f: f[0])
    ult = cuerpo[-1]
    monedas = sorted(c for i, c in cols if i < len(ult) and ult[i].strip() not in ("", "N/A"))
    obs = []
    for f in cuerpo[-VENTANA:]:
        o = {"periodo": f[0].strip()}
        for i, c in cols:
            if c in monedas:
                v = f[i].strip() if i < len(f) else ""
                if v in ("", "N/A"):
                    raise SystemExit(f"{o['periodo']}: falta el tipo de {c} dentro de la ventana")
                o[c] = float(v)
        obs.append(o)
    fechas = [o["periodo"] for o in obs]
    if len(set(fechas)) != len(fechas):
        raise SystemExit("Fechas repetidas en el fichero del BCE")
    fu = {
        "organismo": "Banco Central Europeo (BCE)",
        "operacion": "Euro foreign exchange reference rates (fichero eurofxref-hist)",
        "url": URL, "url_pagina": URL_PAGINA, "licencia": URL_LICENCIA,
        "licencia_nombre": "Aviso legal y copyright del BCE: uso libre citando al BCE como fuente",
        "cita": "Source: European Central Bank, euro foreign exchange reference rates (eurofxref-hist)",
        "nota_actualizacion": "«ultima_actualizacion_fuente» es la fecha del último tipo publicado en el fichero.",
        "sha256": sha(crudo), "fecha_descarga": hoy(), "ultima_actualizacion_fuente": fechas[-1],
    }
    obj = {
        "dataset": "bce_tipos_cambio",
        "descripcion": "Tipos de cambio de referencia del euro publicados por el BCE (unidades de divisa por 1 EUR), una fila por día laborable.",
        "unidad": "unidades de divisa por 1 EUR", "moneda": "EUR",
        "primer_periodo": fechas[0], "ultimo_periodo": fechas[-1], "monedas": monedas,
        "notas_metodologicas": [
            "Cada valor indica cuántas unidades de la divisa equivalen a 1 euro; el euro vale 1. Para pasar de A a B se divide por el tipo de A y se multiplica por el de B (cruce a través del euro).",
            "El BCE publica los tipos los días laborables hacia las 16:00 CET (excepto días de cierre de TARGET), tras la concertación entre bancos centrales hacia las 14:10 CET. Son tipos de referencia solo con fines informativos; el BCE desaconseja usarlos en transacciones.",
            "Se conservan las divisas con tipo en la última fecha (el BCE retira las que dejan de cotizar, como el lev búlgaro tras la entrada de Bulgaria en el euro) y las últimas fechas publicadas.",
        ],
        "series": [{"id": "eurofxref", "nombre": "Euro foreign exchange reference rates", "fuente": fu, "observaciones": obs}],
    }
    guardar_json(DATA / "bce_tipos_cambio.json", obj)
    print(f"bce_tipos_cambio: {len(obs)} fechas, de {fechas[0]} a {fechas[-1]}; {len(monedas)} divisas")
    return 0


if __name__ == "__main__":
    sys.exit(main())
