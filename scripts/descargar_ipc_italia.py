#!/usr/bin/env python3
"""Italia (ISTAT): NIC (indice dei prezzi al consumo per l'intera collettività), totale, enlazado a base 2025 = 100 -> data/ipc_italia.json.

Fuente: ISTAT, esploradati (servicio SDMX abierto, sin cuenta ni clave), flujos 167_745_DF_DCSP_NIC1B2025_5 (mensual 1996-2025, bases 1995, 2010 y 2015)
y 167_745_DF_DCSP_NIC1B2025_1 (mensual desde 2026, base 2025). ISTAT publica cada tramo en su base; este script los ENLAZA (CÁLCULO PROPIO,
el método estándar de cambio de base): al cambiar de base, la serie antigua se multiplica por 100 / (media del año de la nueva base en la serie antigua).
  base 1995 -> base 2010: 100 / media(2010);  base 2010 -> base 2015: 100 / media(2015);  base 2015 -> base 2025: 100 / media(2025).
Cada enlace se comprueba contra la variación tendencial que publica el propio ISTAT (medida 7) en los 12 meses siguientes (tolerancia 0,15 puntos por el
redondeo a un decimal); si no cuadra, el script aborta. Mensual desde 2000-01.
Uso: .venv/bin/python scripts/descargar_ipc_italia.py
"""
from __future__ import annotations

import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun_ipc import INICIO, guardar, pedir, sha  # noqa: E402

API = "https://esploradati.istat.it/SDMXWS/rest/data/"
NS = {"g": "http://www.sdmx.org/resources/sdmxml/schemas/v2_1/data/generic"}
TOLERANCIA_PP = 0.15


def bajar(flujo: str, clave: str) -> tuple[dict[str, float], bytes, str]:
    url = f"{API}{flujo}/{clave}"
    crudo = pedir(url)
    series = ET.fromstring(crudo).findall(".//g:Series", NS)
    if len(series) != 1:
        raise SystemExit(f"{url}: se esperaba 1 serie y hay {len(series)}")
    d = {o.find("g:ObsDimension", NS).get("value"): float(o.find("g:ObsValue", NS).get("value")) for o in series[0].findall("g:Obs", NS)}
    return d, crudo, url


def media(d: dict[str, float], anio: int) -> float:
    v = [d[f"{anio}-{m:02d}"] for m in range(1, 13)]
    return sum(v) / 12


def main() -> int:
    F5, F1 = "167_745_DF_DCSP_NIC1B2025_5", "167_745_DF_DCSP_NIC1B2025_1"
    # DATA_TYPE: 1 = base 1995 (1996-2010), 9 = base 2010 (2011-2015), 39 = base 2015 (2016-2025), 85 = base 2025 (desde 2026); medida 4 = índice, 7 = variación tendencial %
    i95, c1, u1 = bajar(F5, "M.IT.1.4.00")
    i10, c2, u2 = bajar(F5, "M.IT.9.4.00")
    i15, c3, u3 = bajar(F5, "M.IT.39.4.00")
    i25, c4, u4 = bajar(F1, "M.IT.85.4.00")
    v10, _, _ = bajar(F5, "M.IT.9.7.00")
    v15, _, _ = bajar(F5, "M.IT.39.7.00")
    v25, _, _ = bajar(F1, "M.IT.85.7.00")
    assert min(i95) <= "1996-01" and max(i95) == "2010-12" and min(i10) == "2011-01" and max(i10) == "2015-12" \
        and min(i15) == "2016-01" and max(i15) == "2025-12" and min(i25) == "2026-01", "tramos de ISTAT con periodos inesperados"
    k10, k15, k25 = 100 / media(i95, 2010), 100 / media(i10, 2015), 100 / media(i15, 2025)  # coeficientes de enlace
    # Variación tendencial calculada con las series enlazadas frente a la publicada por ISTAT, 12 meses tras cada enlace
    def comprobar(nombre, nuevo, previo, factor_prev, publicada, anio):
        for m in range(1, 13):
            p, q = f"{anio}-{m:02d}", f"{anio - 1}-{m:02d}"
            calc = (nuevo[p] / (previo[q] * factor_prev) - 1) * 100
            if abs(calc - publicada[p]) > TOLERANCIA_PP:
                raise SystemExit(f"Enlace {nombre}: {p} da {calc:.2f} % y ISTAT publica {publicada[p]} %")
    comprobar("base 2010 -> 2015", i15, i10, k15, v15, 2016)
    for p in [m for m in sorted(i25) if m[:4] == "2026"]:  # el año 2026 puede estar incompleto: se comprueba lo publicado
        q = f"2025-{p[5:]}"
        calc = (i25[p] / (i15[q] * k25) - 1) * 100
        if abs(calc - v25[p]) > TOLERANCIA_PP:
            raise SystemExit(f"Enlace base 2015 -> 2025: {p} da {calc:.2f} % y ISTAT publica {v25[p]} %")
    for m in range(1, 13):  # enlace 1995 -> 2010: variación de 2011 respecto a 2010
        p, q = f"2011-{m:02d}", f"2010-{m:02d}"
        calc = (i10[p] / (i95[q] * k10) - 1) * 100
        if abs(calc - v10[p]) > TOLERANCIA_PP:
            raise SystemExit(f"Enlace base 1995 -> 2010: {p} da {calc:.2f} % y ISTAT publica {v10[p]} %")
    idx = {}
    for p, v in i95.items():
        idx[p] = v * k10 * k15 * k25
    for p, v in i10.items():
        idx[p] = v * k15 * k25
    for p, v in i15.items():
        idx[p] = v * k25
    idx.update(i25)
    idx = {k: v for k, v in idx.items() if k >= INICIO}
    guardar(
        "ipc_italia", idx,
        descripcion="NIC de Italia (indice dei prezzi al consumo per l'intera collettività, totale), mensual, enlazado a base 2025 = 100 (ISTAT).",
        unidad="índice (2025 = 100, enlazado)", moneda="EUR",
        notas=[
            "ISTAT, NIC totale (Ecoicop 00), publicado en bases 1995 (hasta 2010), 2010 (2011-2015), 2015 (2016-2025) y 2025 (desde 2026).",
            "CÁLCULO PROPIO sobre los índices oficiales: las series antiguas se enlazan a base 2025 = 100 multiplicándolas por 100 / (media del año de la nueva base en la serie antigua); cada enlace se comprueba contra la variación tendencial publicada por ISTAT (tolerancia 0,15 puntos).",
            "Se actualiza una cantidad entre dos meses multiplicándola por el cociente de los índices de ambos meses; el enlace de bases no cambia ese cociente dentro de cada tramo.",
            "ISTAT publica el IPC de cada mes a mediados del mes siguiente (estimación preliminar a final de mes); el último mes es el último publicado en la fecha de descarga.",
        ],
        serie_id="nic_totale_base2025_enlazado", serie_nombre="NIC, indice generale (Ecoicop 00), enlazado a base 2025 = 100", decimales=5,
        extra_serie={"coeficientes_enlace": [
            {"periodo": "2010", "descripcion": "base 1995 -> 2010 (100 / media 2010)", "valor": round(k10, 6)},
            {"periodo": "2015", "descripcion": "base 2010 -> 2015 (100 / media 2015)", "valor": round(k15, 6)},
            {"periodo": "2025", "descripcion": "base 2015 -> 2025 (100 / media 2025)", "valor": round(k25, 6)}]},
        fuente={
            "organismo": "Istituto nazionale di statistica (ISTAT)",
            "operacion": "Prezzi al consumo per l'intera collettività (NIC), totale",
            "serie": "167_745_DF_DCSP_NIC1B2025_5 (DATA_TYPE 1, 9, 39) y 167_745_DF_DCSP_NIC1B2025_1 (DATA_TYPE 85), misura 4, Ecoicop 00, Italia",
            "url": u3, "url_complementaria": [u1, u2, u4], "url_pagina": "https://www.istat.it/tag/prezzi-al-consumo/",
            "licencia": "https://www.istat.it/note-legali/",
            "licencia_nombre": "ISTAT, note legali: Creative Commons Attribuzione 4.0 (CC BY 4.0): riutilizzo citando ISTAT come fonte",
            "cita": "Fonte: Istat, indice dei prezzi al consumo per l'intera collettività (NIC), elaborazione propria per il raccordo delle basi",
            "nota_actualizacion": "El servicio SDMX de ISTAT no informa de la fecha de publicación; se indica la fecha de descarga. El último mes está en «ultimo_periodo».",
            "sha256": sha(c1, c2, c3, c4),
        })
    return 0


if __name__ == "__main__":
    sys.exit(main())
