#!/usr/bin/env python3
"""España (INE): IPC general nacional, índice mensual (base 2021 = 100) -> data/ipc_espana.json.

Fuente: Instituto Nacional de Estadística, operación «Índice de Precios de Consumo (IPC)», serie IPC251852
«Nacional. Índice general. Índice» (API Tempus: servicios.ine.es). Tabla equivalente en www.ine.es: t=50902.
La serie va de enero de 2002 al último mes publicado. Para la comprobación cruzada se descarga también la serie
IPC251856 «Variación anual» (tasa anual publicada) y se verifica que coincide, a un decimal, con la que sale del índice.
Uso: .venv/bin/python scripts/descargar_ipc_espana.py
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import sys
import time
import urllib.request
from pathlib import Path
from urllib.parse import urlparse

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun import DATA, guardar_json  # noqa: E402

HOST = "servicios.ine.es"
API = "https://servicios.ine.es/wstempus/js/ES/DATOS_SERIE/{cod}?date=19920101:20991231"
COD_INDICE, COD_TASA_ANUAL = "IPC251852", "IPC251856"
URL_PAGINA = "https://www.ine.es/jaxiT3/Tabla.htm?t=50902"
URL_LICENCIA = "https://www.ine.es/aviso_legal"
UA = "CifraUtil-datos/1.0 (descarga de estadisticas oficiales; sitio de calculadoras)"
MAX_INTENTOS = 3


def bajar(url: str) -> tuple[list, str]:
    if urlparse(url).hostname != HOST:
        raise RuntimeError(f"Dominio no permitido: {url}")
    ultimo = None
    for intento in range(1, MAX_INTENTOS + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=120) as r:
                crudo = r.read()
            return json.loads(crudo.decode("utf-8"))["Data"], hashlib.sha256(crudo).hexdigest()
        except Exception as e:  # noqa: BLE001
            ultimo = e
            time.sleep(2 * intento)
    raise RuntimeError(f"No se pudo descargar {url}: {ultimo}")


def a_dict(data: list) -> dict[str, float]:
    out = {}
    for x in data:
        if x.get("Secreto") or x.get("Valor") is None:
            continue
        if not 1 <= x["FK_Periodo"] <= 12:
            raise RuntimeError(f"Periodo no mensual: {x}")
        out[f"{x['Anyo']}-{x['FK_Periodo']:02d}"] = x["Valor"]
    return out


def main() -> int:
    idx_raw, sha = bajar(API.format(cod=COD_INDICE))
    tasa_raw, _ = bajar(API.format(cod=COD_TASA_ANUAL))
    idx, tasa = a_dict(idx_raw), a_dict(tasa_raw)
    meses = sorted(idx)
    # Sin huecos entre el primer y el último mes
    a, m = map(int, meses[0].split("-"))
    esperado = []
    while f"{a}-{m:02d}" <= meses[-1]:
        esperado.append(f"{a}-{m:02d}")
        m += 1
        if m == 13:
            a, m = a + 1, 1
    if esperado != meses:
        raise SystemExit("La serie del IPC tiene huecos: " + ", ".join(sorted(set(esperado) - set(meses))))
    # Comprobación cruzada con la tasa anual que publica el propio INE
    malos = []
    for p, v in tasa.items():
        y, mm = p.split("-")
        previo = f"{int(y) - 1}-{mm}"
        if p in idx and previo in idx and abs(round((idx[p] / idx[previo] - 1) * 100, 1) - v) > 0.051:
            malos.append(p)
    if malos:
        raise SystemExit(f"El índice no cuadra con la tasa anual publicada en: {malos[:10]}")
    hoy = dt.date.today().isoformat()
    obj = {
        "dataset": "ipc_espana",
        "descripcion": "IPC general nacional de España: índice mensual, base 2021 = 100 (INE).",
        "unidad": "índice (base 2021 = 100)",
        "moneda": "n/a",
        "ultimo_periodo": meses[-1],
        "primer_periodo": meses[0],
        "notas_metodologicas": [
            "Serie INE IPC251852 «Nacional. Índice general. Índice», base 2021 = 100 (la media de 2021 es 100).",
            "Se actualiza una cantidad entre dos meses multiplicándola por el cociente de los índices de ambos meses.",
            "El INE publica el IPC de cada mes a mediados del mes siguiente; el último mes es el último publicado en la fecha de descarga.",
            "Comprobación en la descarga: la variación anual calculada con el índice coincide, a un decimal, con la tasa anual publicada por el INE (serie IPC251856) en todos los meses.",
        ],
        "series": [{
            "id": "ipc_general_nacional",
            "nombre": "Nacional. Índice general. Índice",
            "fuente": {
                "organismo": "Instituto Nacional de Estadística (INE)",
                "operacion": "Índice de Precios de Consumo (IPC), base 2021",
                "serie": COD_INDICE,
                "url": API.format(cod=COD_INDICE),
                "url_pagina": URL_PAGINA,
                "licencia": URL_LICENCIA,
                "licencia_nombre": "Aviso legal del INE: reutilización de la información citando al INE como fuente",
                "cita": "Fuente: Instituto Nacional de Estadística (INE), IPC general nacional, base 2021",
                "fecha_descarga": hoy,
                "ultima_actualizacion_fuente": hoy,
                "nota_actualizacion": "La API del INE no informa de la fecha de publicación; se indica la fecha de descarga. El último mes está en «ultimo_periodo».",
                "sha256": sha,
            },
            "observaciones": [{"periodo": p, "valor": idx[p]} for p in meses],
        }],
    }
    guardar_json(DATA / "ipc_espana.json", obj)
    print(f"IPC España: {len(meses)} meses, de {meses[0]} a {meses[-1]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
