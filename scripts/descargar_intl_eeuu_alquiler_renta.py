#!/usr/bin/env python3
"""EE. UU. (U.S. Census Bureau): alquiler bruto mediano (B25064) y renta mediana de los hogares (B19013) por condado y estado.

Fuente: ACS 5 años 2020-2024, ficheros públicos «Table-Based Summary File» de www2.census.gov (sin clave de API ni cuenta).
Genera, con la misma estructura que data/intl_eeuu_valor_vivienda_condados.json:
  - data/intl_eeuu_alquiler_condados.json  (B25064 Median Gross Rent, USD al mes; condados + estados + total nacional)
  - data/intl_eeuu_renta_condados.json     (B19013 Median Household Income in the Past 12 Months, USD al año; condados + estados + total nacional)
Puerto Rico se excluye (como en el resto de datos de EE. UU. de la fábrica: 50 estados + DC).
Sin dato = el Census no publica estimación (códigos negativos): valor null y NO se inventa nada (esas páginas no se publican).
Uso: .venv/bin/python scripts/descargar_intl_eeuu_alquiler_renta.py
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun_intl import DATA, RAW_INTL, bajar, guardar_json  # noqa: E402
from descargar_intl_eeuu import (ACS5, EXCLUIR_PR, LIC_TXT, URL_ACS, URL_ACS_SF, URL_LICENCIA, leer_dat, leer_nombres,  # noqa: E402
                                 num)

SF = "https://www2.census.gov/programs-surveys/acs/summary_file"
TABLAS = {
    "alquiler": {
        "tabla": "b25064", "fichero": "intl_eeuu_alquiler_condados.json", "dataset": "intl_eeuu_alquiler_condados",
        "titulo": "B25064 Median Gross Rent (Dollars)",
        "descripcion": "EE. UU.: alquiler bruto mediano mensual (renta + suministros básicos) de las viviendas alquiladas con renta en efectivo, por condado, estado y total nacional (ACS 5 años 2020-2024).",
        "unidad": "dólares (USD) nominales al mes", "dec": 0,
        "notas": [
            "ALQUILER BRUTO MEDIANO (B25064): renta contractual más el coste medio estimado de suministros (agua, luz, gas) y combustibles, "
            "de las viviendas alquiladas con renta en efectivo. Es una estimación muestral de la encuesta, NO el precio de un anuncio ni de un contrato nuevo.",
            "Moneda: dólares estadounidenses nominales (importes mensuales). 'margen_error_90' es el margen de error al 90 % publicado por el Census.",
            "valor null = el Census no publica estimación (muestra insuficiente); 'codigo_fuente' conserva el código original.",
            "ACS 5 años agrega 60 meses de datos (2020-2024): más estable y con cobertura de todos los condados."],
    },
    "renta": {
        "tabla": "b19013", "fichero": "intl_eeuu_renta_condados.json", "dataset": "intl_eeuu_renta_condados",
        "titulo": "B19013 Median Household Income in the Past 12 Months (in 2024 Inflation-Adjusted Dollars)",
        "descripcion": "EE. UU.: renta mediana de los hogares (dólares de 2024) por condado, estado y total nacional (ACS 5 años 2020-2024).",
        "unidad": "dólares (USD) de 2024 al año", "dec": 0,
        "notas": [
            "RENTA MEDIANA DE LOS HOGARES (B19013): ingresos anuales antes de impuestos de los hogares en los 12 meses anteriores a la encuesta, "
            "expresados en dólares de 2024 ajustados por inflación. Es una estimación muestral con margen de error, NO la renta de una persona ni un salario.",
            "'margen_error_90' es el margen de error al 90 % publicado por el Census.",
            "valor null = el Census no publica estimación (muestra insuficiente); 'codigo_fuente' conserva el código original.",
            "ACS 5 años agrega 60 meses de datos (2020-2024): más estable y con cobertura de todos los condados."],
    },
}


def fuente(cfg, meta_dat, meta_geo):
    t = cfg["tabla"].upper()
    return {
        "organismo": "U.S. Census Bureau",
        "estadistica": f"American Community Survey 5-Year 2020-2024, tabla {t} ({cfg['titulo'].split(' ', 1)[1]})",
        "url": f"{SF}/2024/table-based-SF/data/5YRData/acsdt5y2024-{cfg['tabla']}.dat",
        "url_geos": ACS5["geos"], "url_pagina": URL_ACS_SF, "url_pagina_acs": URL_ACS,
        "licencia": URL_LICENCIA, "licencia_nombre": LIC_TXT,
        "cita": "Source: U.S. Census Bureau, American Community Survey 5-Year 2020-2024",
        "fecha_descarga": meta_dat["fecha_descarga"][:10], "sha256": meta_dat["sha256"],
        "ultima_modificacion_fichero": meta_dat.get("last_modified"),
    }


def bloque(valores, geo):
    v, m = valores.get(geo, ("", ""))
    val, moe = num(v), num(m)
    b = {"periodo": "2024", "periodo_detalle": "2020-2024", "valor": val, "margen_error_90": moe}
    if val is None:
        b["codigo_fuente"] = v or "sin dato"
    return b


def generar(clave: str) -> tuple[int, int]:
    cfg = TABLAS[clave]
    d = RAW_INTL / "eeuu"
    m = bajar(f"{SF}/2024/table-based-SF/data/5YRData/acsdt5y2024-{cfg['tabla']}.dat", d / f"acs5_2024_{cfg['tabla']}.dat")
    g = bajar(ACS5["geos"], d / "Geos20245YR.txt")
    vals = leer_dat(d / f"acs5_2024_{cfg['tabla']}.dat")
    est = leer_nombres(d / "Geos20245YR.txt", "040")
    con = leer_nombres(d / "Geos20245YR.txt", "050")
    estados, condados = [], []
    for geo, nombre in sorted(est.items()):
        fips = geo.split("US")[1]
        if fips != EXCLUIR_PR:
            estados.append({"zona": fips, "nombre": nombre, **bloque(vals, geo)})
    for geo, nombre in sorted(con.items()):
        fips = geo.split("US")[1]
        if not fips.startswith(EXCLUIR_PR):
            condados.append({"zona": fips, "estado": fips[:2], "nombre": nombre, **bloque(vals, geo)})
    pais = {"zona": "US", "nombre": "United States", **bloque(vals, "0100000US")}
    guardar_json(DATA / cfg["fichero"], {
        "dataset": cfg["dataset"], "descripcion": cfg["descripcion"], "unidad": cfg["unidad"], "moneda": "USD",
        "notas_metodologicas": cfg["notas"], "fuente": fuente(cfg, m, g), "tabla": cfg["titulo"],
        "pais": pais, "estados": estados, "condados": condados,
    }, compacto=True)
    return len(estados), len(condados)


def main() -> int:
    for clave in TABLAS:
        ne, nc = generar(clave)
        print(f"{clave}: estados {ne}, condados {nc}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
