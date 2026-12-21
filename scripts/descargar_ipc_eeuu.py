#!/usr/bin/env python3
"""EE. UU. (BLS): CPI-U, todos los artículos, media urbana de EE. UU., sin ajuste estacional (serie CUUR0000SA0) -> data/ipc_eeuu.json.

Fuente: U.S. Bureau of Labor Statistics, página de datos de la serie (data.bls.gov/timeseries/CUUR0000SA0, todos los años;
sin clave ni cuenta). La API pública v1 del BLS permite solo 25 consultas al día por IP y 3 años por consulta, y se agota
con facilidad; la tabla de la serie trae todos los años en una sola petición. Índice 1982-84 = 100, mensual, desde 2000-01.
El BLS no recogió precios en octubre de 2025 (cierre de la Administración federal): ese mes no tiene índice («-(X)» en la
tabla) y se guarda como mes sin dato (`meses_sin_dato`); la calculadora no deja elegirlo y no se interpola.
Uso: .venv/bin/python scripts/descargar_ipc_eeuu.py
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun_ipc import INICIO, guardar, pedir, sha  # noqa: E402

SERIE = "CUUR0000SA0"
URL = f"https://data.bls.gov/timeseries/{SERIE}?years_option=all_years&include_graphs=false&output_view=data"
MESES_SIN_DATO = ("2025-10",)


def main() -> int:
    crudo = pedir(URL)
    t = crudo.decode("utf-8", errors="replace")
    # La página debe describir exactamente la serie citada
    for esperado in (SERIE, "All items in U.S. city average, all urban consumers, not seasonally adjusted", "1982-84=100"):
        if esperado not in t:
            raise SystemExit(f"La página del BLS no contiene «{esperado}»: ¿cambió el formato?")
    idx = {}
    for fila in re.findall(r"<TR[^>]*>(.*?)</TR>", t, re.S | re.I):
        m = re.match(r'\s*<TH scope="row">(\d{4})</TH>(.*)', fila, re.S | re.I)
        if not m:
            continue
        celdas = [html.unescape(re.sub(r"<[^>]+>", "", c)).strip() for c in re.findall(r"<TD[^>]*>(.*?)</TD>", m.group(2), re.S | re.I)]
        if len(celdas) != 14:  # 12 meses + media anual + media del primer/segundo semestre según la tabla
            raise SystemExit(f"Fila {m.group(1)} con {len(celdas)} celdas")
        for mes, c in enumerate(celdas[:12], 1):
            if re.fullmatch(r"\d+\.\d+", c):
                idx[f"{m.group(1)}-{mes:02d}"] = float(c)
    idx = {k: v for k, v in idx.items() if k >= INICIO}
    guardar(
        "ipc_eeuu", idx,
        descripcion="IPC-U de EE. UU. (todos los artículos, media urbana, sin ajuste estacional): índice mensual, 1982-84 = 100 (BLS).",
        unidad="índice (1982-84 = 100)", moneda="USD", huecos=MESES_SIN_DATO,
        notas=[
            f"Serie BLS {SERIE}: Consumer Price Index for All Urban Consumers (CPI-U), U.S. city average, All items, not seasonally adjusted; base 1982-84 = 100.",
            "Se actualiza una cantidad entre dos meses multiplicándola por el cociente de los índices de ambos meses.",
            "El BLS publica el IPC de cada mes a mediados del mes siguiente; el último mes es el último publicado en la fecha de descarga. Los últimos valores pueden revisarse.",
            "Octubre de 2025: el BLS no publicó índice (cierre de la Administración federal, nota «Data unavailable due to the 2025 lapse in appropriations» de la propia tabla); no se interpola.",
        ],
        serie_id="cpi_u_us_city_average", serie_nombre="All items in U.S. city average, all urban consumers, not seasonally adjusted (CUUR0000SA0)",
        fuente={
            "organismo": "U.S. Bureau of Labor Statistics (BLS)",
            "operacion": "Consumer Price Index for All Urban Consumers (CPI-U)",
            "serie": SERIE, "url": URL, "url_pagina": "https://www.bls.gov/cpi/",
            "licencia": "https://www.bls.gov/opub/copyright-information.htm",
            "licencia_nombre": "Información del BLS de dominio público; se puede reutilizar citando la fuente",
            "cita": f"Source: U.S. Bureau of Labor Statistics, CPI-U ({SERIE})",
            "nota_actualizacion": "La página del BLS no informa de la fecha de publicación; se indica la fecha de descarga. El último mes está en «ultimo_periodo».",
            "sha256": sha(crudo),
        })
    return 0


if __name__ == "__main__":
    sys.exit(main())
