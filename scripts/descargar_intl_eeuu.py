#!/usr/bin/env python3
"""EE. UU. (U.S. Census Bureau): valor de la vivienda por estado/condado (ACS) y precio mediano de vivienda nueva (NRS).

1) ACS tabla B25077 «Median value (dollars)» de viviendas ocupadas por sus propietarios. Es el valor que
   DECLARAN los propietarios en la encuesta (estimación), NO un precio de venta. Se usan los ficheros públicos
   «Table-Based Summary File» de www2.census.gov (no la API api.census.gov, que exige clave):
     - ACS 1 año 2025 (estados + DC): periodo "2025".
     - ACS 5 años 2020-2024 (estados + DC y los ~3.200 condados): periodo "2024" (detalle "2020-2024").
2) Survey of Construction / New Residential Sales: precio mediano y medio de las casas nuevas vendidas
   (incluye el terreno), EE. UU. y 4 regiones censales; trimestral y anual (tabla Q6) y mensual nacional.

Puerto Rico se excluye (la calculadora cubre los 50 estados + DC).
Uso: .venv/bin/python scripts/descargar_intl_eeuu.py
"""
from __future__ import annotations

import datetime as dt
import sys
import warnings
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun_intl import DATA, RAW_INTL, bajar, guardar_json  # noqa: E402

SF = "https://www2.census.gov/programs-surveys/acs/summary_file"
ACS1 = {"anio": 2025, "dat": f"{SF}/2025/table-based-SF/data/1YRData/acsdt1y2025-b25077.dat",
        "geos": f"{SF}/2025/table-based-SF/documentation/Geos20251YR.txt"}
ACS5 = {"anio": 2024, "dat": f"{SF}/2024/table-based-SF/data/5YRData/acsdt5y2024-b25077.dat",
        "geos": f"{SF}/2024/table-based-SF/documentation/Geos20245YR.txt"}
URL_ACS = "https://www.census.gov/programs-surveys/acs"
URL_ACS_SF = "https://www.census.gov/programs-surveys/acs/data/summary-file.html"
URL_NRS_Q = "https://www.census.gov/construction/nrs/xls/pricereg_cust.xlsx"
URL_NRS_M = "https://www.census.gov/construction/nrs/xls/price_cust.xlsx"
URL_NRS_PAGINA = "https://www.census.gov/construction/nrs/index.html"
URL_LICENCIA = "https://www.census.gov/about/policies/open-gov/open-data.html"
LIC_TXT = ("Datos del gobierno federal de EE. UU. (U.S. Census Bureau), de dominio público y reutilización libre; "
           "se pide citar la fuente (Census Bureau Open Data policy)")
EXCLUIR_PR = "72"


def leer_dat(ruta: Path) -> dict:
    out = {}
    for i, linea in enumerate(ruta.read_text(encoding="utf-8").splitlines()):
        if i == 0:
            continue
        g, v, m = linea.split("|")[:3]
        out[g] = (v, m)
    return out


def leer_nombres(ruta: Path, nivel: str) -> dict:
    """GEO_ID -> NAME para SUMLEVEL (040 estado, 050 condado), componente 00 (todo el territorio)."""
    out = {}
    with open(ruta, encoding="utf-8") as f:
        cab = f.readline().rstrip("\n").split("|")
        i_sl, i_c, i_id, i_nm = cab.index("SUMLEVEL"), cab.index("COMPONENT"), cab.index("GEO_ID"), cab.index("NAME")
        for linea in f:
            c = linea.rstrip("\n").split("|")
            if c[i_sl] == nivel and c[i_c] == "00":
                out[c[i_id]] = c[i_nm]
    return out


def num(x):
    try:
        v = int(x)
    except ValueError:
        return None
    return v if v >= 0 else None  # códigos negativos del Census (-666666666 etc.) = sin dato


def bloque_acs(valores, geo, periodo, detalle):
    v, m = valores.get(geo, ("", ""))
    val, moe = num(v), num(m)
    b = {"periodo": periodo, "periodo_detalle": detalle, "valor": val, "margen_error_90": moe}
    if val is None:
        b["codigo_fuente"] = v or "sin dato"
    return b


def fuente_acs(cfg, meta_dat, meta_geo, sufijo):
    return {
        "organismo": "U.S. Census Bureau",
        "estadistica": f"American Community Survey {sufijo}, tabla B25077 (Median Value, owner-occupied housing units)",
        "url": cfg["dat"], "url_geos": cfg["geos"], "url_pagina": URL_ACS_SF, "url_pagina_acs": URL_ACS,
        "licencia": URL_LICENCIA, "licencia_nombre": LIC_TXT,
        "cita": "Source: U.S. Census Bureau, American Community Survey " + sufijo,
        "fecha_descarga": meta_dat["fecha_descarga"][:10], "sha256": meta_dat["sha256"],
        "ultima_modificacion_fichero": meta_dat.get("last_modified"),
    }


NOTAS_ACS = [
    "VALOR DECLARADO POR LOS PROPIETARIOS en la encuesta (B25077: Median value of owner-occupied housing units): "
    "es una estimación muestral de cuánto cree el propietario que vale su vivienda, NO un precio de venta ni de tasación.",
    "Moneda: dólares estadounidenses nominales del año de la encuesta. 'margen_error_90' es el margen de error al 90 % publicado por el Census.",
    "valor null = el Census no publica estimación (muestra insuficiente); 'codigo_fuente' conserva el código original.",
    "ACS 5 años agrega 60 meses de datos (2020-2024): es más estable y cubre todos los condados; ACS 1 año solo cubre áreas de 65.000 o más habitantes.",
]


def acs():
    d1 = RAW_INTL / "eeuu"
    m1 = bajar(ACS1["dat"], d1 / "acs1_2025_b25077.dat")
    g1 = bajar(ACS1["geos"], d1 / "Geos20251YR.txt")
    m5 = bajar(ACS5["dat"], d1 / "acs5_2024_b25077.dat")
    g5 = bajar(ACS5["geos"], d1 / "Geos20245YR.txt")
    v1, v5 = leer_dat(d1 / "acs1_2025_b25077.dat"), leer_dat(d1 / "acs5_2024_b25077.dat")
    est1 = leer_nombres(d1 / "Geos20251YR.txt", "040")
    est5 = leer_nombres(d1 / "Geos20245YR.txt", "040")
    con5 = leer_nombres(d1 / "Geos20245YR.txt", "050")

    def lista(valores, nombres_, cfg, detalle):
        out = []
        for geo, nombre in sorted(nombres_.items()):
            fips = geo.split("US")[1]
            if fips == EXCLUIR_PR:
                continue
            out.append({"zona": fips, "nombre": nombre, **bloque_acs(valores, geo, str(cfg["anio"]), detalle)})
        return out

    guardar_json(DATA / "intl_eeuu_valor_vivienda_estados.json", {
        "dataset": "intl_eeuu_valor_vivienda_estados",
        "descripcion": "EE. UU.: valor mediano declarado de la vivienda ocupada por sus propietarios, por estado (50 + DC).",
        "unidad": "dólares (USD) nominales", "moneda": "USD",
        "notas_metodologicas": NOTAS_ACS,
        "tablas": {
            "acs_1_ano": {"fuente": fuente_acs(ACS1, m1, g1, "1-Year 2025"),
                          "estados": lista(v1, est1, ACS1, str(ACS1["anio"]))},
            "acs_5_anos": {"fuente": fuente_acs(ACS5, m5, g5, "5-Year 2020-2024"),
                           "estados": lista(v5, est5, ACS5, "2020-2024")},
        },
    })
    condados = []
    for geo, nombre in sorted(con5.items()):
        fips = geo.split("US")[1]
        if fips.startswith(EXCLUIR_PR):
            continue
        b = bloque_acs(v5, geo, str(ACS5["anio"]), "2020-2024")
        condados.append({"zona": fips, "estado": fips[:2], "nombre": nombre, **b})
    guardar_json(DATA / "intl_eeuu_valor_vivienda_condados.json", {
        "dataset": "intl_eeuu_valor_vivienda_condados",
        "descripcion": "EE. UU.: valor mediano declarado de la vivienda ocupada por sus propietarios, por condado (ACS 5 años 2020-2024).",
        "unidad": "dólares (USD) nominales", "moneda": "USD",
        "notas_metodologicas": NOTAS_ACS,
        "fuente": fuente_acs(ACS5, m5, g5, "5-Year 2020-2024"),
        "condados": condados,
    }, compacto=True)
    return len([g for g in est5 if not g.endswith('US' + EXCLUIR_PR)]), len(condados)


def nrs():
    import openpyxl
    warnings.simplefilter("ignore")
    mq = bajar(URL_NRS_Q, RAW_INTL / "eeuu" / "nrs_pricereg.xlsx", forzar=True)
    mm = bajar(URL_NRS_M, RAW_INTL / "eeuu" / "nrs_price.xlsx", forzar=True)
    regiones = ["US", "Northeast", "Midwest", "South", "West"]
    nombres = {"US": "Estados Unidos", "Northeast": "Noreste", "Midwest": "Medio Oeste", "South": "Sur", "West": "Oeste"}

    def cifra(x):
        return int(x) if isinstance(x, (int, float)) and not isinstance(x, bool) else None

    wb = openpyxl.load_workbook(RAW_INTL / "eeuu" / "nrs_pricereg.xlsx", data_only=True)
    series = {r: {"zona": r, "nombre": nombres[r], "trimestral": [], "anual": []} for r in regiones}
    for hoja, clave, rx in (("Q6-Price Qtr", "trimestral", "Q"), ("Q6-Price Ann", "anual", "A")):
        for fila in wb[hoja].iter_rows(min_row=7, values_only=True):
            p = fila[0]
            if rx == "Q":
                if not (isinstance(p, str) and len(p) == 6 and p[4] == "Q"):
                    continue
                periodo = f"{p[:4]}T{p[5]}"
            else:
                if not isinstance(p, int):
                    continue
                periodo = str(p)
            if int(periodo[:4]) < 2000:
                continue
            for i, r in enumerate(regiones):
                med, med_est = cifra(fila[1 + i]), cifra(fila[6 + i])
                if med is None and med_est is None:
                    continue
                o = {"periodo": periodo, "mediana": med, "media": med_est}
                if med is None:
                    o["codigo_fuente"] = str(fila[1 + i])
                series[r][clave].append(o)

    wb2 = openpyxl.load_workbook(RAW_INTL / "eeuu" / "nrs_price.xlsx", data_only=True)
    mensual = []
    for fila in wb2["Monthly"].iter_rows(min_row=7, values_only=True):
        if isinstance(fila[0], dt.datetime):
            mensual.append({"periodo": fila[0].strftime("%Y-%m"), "mediana": cifra(fila[1]), "media": cifra(fila[2])})
    mensual = [m for m in mensual if m["periodo"] >= "2015-01"]

    fuente = {
        "organismo": "U.S. Census Bureau y U.S. Department of Housing and Urban Development (HUD)",
        "estadistica": "Survey of Construction - New Residential Sales: Median and Average Sales Price of New Houses Sold",
        "url": URL_NRS_Q, "url_mensual": URL_NRS_M, "url_pagina": URL_NRS_PAGINA,
        "url_metodologia": "https://www.census.gov/construction/soc/methodology.html",
        "licencia": URL_LICENCIA, "licencia_nombre": LIC_TXT,
        "cita": "Source: U.S. Census Bureau and U.S. Department of Housing and Urban Development, Survey of Construction",
        "fecha_descarga": mq["fecha_descarga"][:10],
        "ultima_modificacion_fichero": mq.get("last_modified"), "sha256": mq["sha256"],
        "sha256_mensual": mm["sha256"],
    }
    guardar_json(DATA / "intl_eeuu_precio_vivienda_nueva.json", {
        "dataset": "intl_eeuu_precio_vivienda_nueva",
        "descripcion": "EE. UU.: precio mediano y medio de las viviendas unifamiliares NUEVAS vendidas, nacional y por región censal.",
        "unidad": "dólares (USD) nominales por vivienda (no por m2)", "moneda": "USD",
        "notas_metodologicas": [
            "Precio de venta de casas NUEVAS (new privately-owned houses sold, Survey of Construction), incluye el terreno. "
            "No representa a la vivienda usada, que es la mayoría del mercado.",
            "Mediana y media del precio de venta de las operaciones del periodo. Los valores del último periodo son preliminares y se revisan.",
            "Regiones censales: Northeast, Midwest, South, West. Trimestre 'AAAAT#', año 'AAAA', mes 'AAAA-MM' (serie mensual solo nacional, sin ajuste estacional).",
            "mediana null = no disponible o retenida por la fuente por no cumplir estándares de publicación ('codigo_fuente').",
        ],
        "fuente": fuente,
        "regiones": list(series.values()),
        "nacional_mensual": {"zona": "US", "nombre": "Estados Unidos", "observaciones": mensual},
    })
    return len(series)


def main() -> int:
    ne, nc = acs()
    nr = nrs()
    print(f"estados: {ne}, condados: {nc}, regiones NRS: {nr}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
