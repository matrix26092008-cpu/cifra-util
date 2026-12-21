#!/usr/bin/env python3
"""OMS: Patrones de Crecimiento Infantil (WHO Child Growth Standards) -> data/who_crecimiento_lms.json.

Descarga las tablas oficiales (xlsx, columnas Month, L, M, S) de www.who.int / cdn.who.int:
  - peso para la edad (weight-for-age), 0 a 5 años, niños y niñas, un valor por mes (0 a 60);
  - longitud para la edad (length-for-age), 0 a 2 años (tumbado), meses 0 a 23;
  - estatura para la edad (height-for-age), 2 a 5 años (de pie), meses 24 a 60;
  - índice de masa corporal para la edad (BMI-for-age): Patrones de Crecimiento Infantil 0 a 5 años (meses 0 a 60, 2006) y
    Referencia OMS 2007 de 5 a 19 años (meses 61 a 228), tablas ampliadas de z-scores, niños y niñas.
Guarda L, M y S de cada mes con la fuente, la URL, la fecha de descarga y el sha256 de cada fichero.
Uso: .venv/bin/python scripts/descargar_who_crecimiento.py
Sin claves ni cuentas. Máximo 3 intentos por fichero.
"""
from __future__ import annotations

import datetime as dt
import email.utils
import hashlib
import io
import sys
import time
import urllib.request
from pathlib import Path
from urllib.parse import urlparse

import openpyxl

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun import DATA, guardar_json  # noqa: E402

BASE = "https://cdn.who.int/media/docs/default-source/child-growth/child-growth-standards/indicators"
BASE_REF = "https://cdn.who.int/media/docs/default-source/child-growth/growth-reference-5-19-years"
PAGINAS = {"peso": "https://www.who.int/tools/child-growth-standards/standards/weight-for-age",
           "talla": "https://www.who.int/tools/child-growth-standards/standards/length-height-for-age",
           "imc": "https://www.who.int/toolkits/child-growth-standards/standards/body-mass-index-for-age-bmi-for-age"}
PAGINA_IMC_REF = "https://www.who.int/tools/growth-reference-data-for-5to19-years/indicators/bmi-for-age"
LICENCIA = "https://www.who.int/about/policies/publishing/copyright"
HOSTS = {"cdn.who.int", "www.who.int"}
UA = "CifraUtil-datos/1.0 (descarga de estadisticas oficiales; sitio de calculadoras)"
# (id, indicador, sexo, fichero, primer mes, último mes, qué mide)
# Los 6 primeros son los de peso y talla; los de IMC llevan «ref» (Referencia 2007, 5 a 19 años) o su fichero en .../body-mass-index-for-age/
SERIES = [
    ("peso_ninos", "peso", "nino", "weight-for-age/wfa_boys_0-to-5-years_zscores.xlsx", 0, 60, "Peso para la edad, niños, 0 a 5 años (kg)"),
    ("peso_ninas", "peso", "nina", "weight-for-age/wfa_girls_0-to-5-years_zscores.xlsx", 0, 60, "Peso para la edad, niñas, 0 a 5 años (kg)"),
    ("talla_ninos_0_23", "talla", "nino", "length-height-for-age/lhfa_boys_0-to-2-years_zscores.xlsx", 0, 23, "Longitud (tumbado) para la edad, niños, 0 a 23 meses (cm)"),
    ("talla_ninas_0_23", "talla", "nina", "length-height-for-age/lhfa_girls_0-to-2-years_zscores.xlsx", 0, 23, "Longitud (tumbada) para la edad, niñas, 0 a 23 meses (cm)"),
    ("talla_ninos_24_60", "talla", "nino", "length-height-for-age/lhfa_boys_2-to-5-years_zscores.xlsx", 24, 60, "Estatura (de pie) para la edad, niños, 24 a 60 meses (cm)"),
    ("talla_ninas_24_60", "talla", "nina", "length-height-for-age/lhfa_girls_2-to-5-years_zscores.xlsx", 24, 60, "Estatura (de pie) para la edad, niñas, 24 a 60 meses (cm)"),
    ("imc_ninos_0_23", "imc", "nino", "body-mass-index-for-age/bmi_boys_0-to-2-years_zcores.xlsx", 0, 23, "IMC para la edad (longitud tumbado), niños, 0 a 23 meses (kg/m²)"),
    ("imc_ninas_0_23", "imc", "nina", "body-mass-index-for-age/bmi_girls_0-to-2-years_zscores.xlsx", 0, 23, "IMC para la edad (longitud tumbada), niñas, 0 a 23 meses (kg/m²)"),
    ("imc_ninos_24_60", "imc", "nino", "body-mass-index-for-age/bmi_boys_2-to-5-years_zscores.xlsx", 24, 60, "IMC para la edad (estatura de pie), niños, 24 a 60 meses (kg/m²)"),
    ("imc_ninas_24_60", "imc", "nina", "body-mass-index-for-age/bmi_girls_2-to-5-years_zscores.xlsx", 24, 60, "IMC para la edad (estatura de pie), niñas, 24 a 60 meses (kg/m²)"),
    ("imc_ninos_61_228", "imc", "nino", "REF:bmi-for-age-(5-19-years)/bmi-boys-z-who-2007-exp.xlsx", 61, 228, "IMC para la edad, niños, 5 a 19 años (meses 61 a 228, kg/m²)"),
    ("imc_ninas_61_228", "imc", "nina", "REF:bmi-for-age-(5-19-years)/bmi-girls-z-who-2007-exp.xlsx", 61, 228, "IMC para la edad, niñas, 5 a 19 años (meses 61 a 228, kg/m²)"),
]


def bajar(url: str):
    if urlparse(url).hostname not in HOSTS:
        raise RuntimeError("Dominio no permitido")
    ultimo = None
    for intento in range(1, 4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=120) as r:
                return r.read(), r.headers.get("Last-Modified")
        except Exception as e:  # noqa: BLE001
            ultimo = e
            time.sleep(2 * intento)
    raise RuntimeError(f"No se pudo descargar {url}: {ultimo}")


def leer_lms(crudo: bytes, m0: int, m1: int, vigencia: str = "2006") -> list[dict]:
    ws = openpyxl.load_workbook(io.BytesIO(crudo), read_only=True).active
    filas = list(ws.iter_rows(values_only=True))
    cab = [str(c).strip() if c is not None else "" for c in filas[0]]
    if cab[:4] != ["Month", "L", "M", "S"]:
        raise SystemExit(f"Cabecera inesperada: {cab[:6]}")
    obs = []
    for f in filas[1:]:
        if f[0] is None:
            continue
        mes = int(f[0])
        if m0 <= mes <= m1:
            obs.append({"mes": mes, "L": float(f[1]), "M": float(f[2]), "S": float(f[3]), "vigencia": vigencia})
    if [o["mes"] for o in obs] != list(range(m0, m1 + 1)):
        raise SystemExit("La tabla de la OMS tiene meses salteados o faltan meses")
    return obs


def main() -> int:
    ahora = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")
    series = []
    for sid, ind, sexo, rel, m0, m1, nombre in SERIES:
        ref = rel.startswith("REF:")  # Referencia OMS 2007 (5 a 19 años); el resto, Patrones 2006 (0 a 5 años)
        url = f"{BASE_REF}/{rel[4:]}" if ref else f"{BASE}/{rel}"
        vig = "2007" if ref else "2006"
        crudo, lm = bajar(url)
        actualiza = email.utils.parsedate_to_datetime(lm).strftime("%Y-%m-%d") if lm else None
        series.append({
            "id": sid, "indicador": ind, "sexo": sexo, "nombre": nombre, "mes_primero": m0, "mes_ultimo": m1, "vigencia": vig,
            "fuente": {"organismo": "Organización Mundial de la Salud (OMS / WHO)",
                       "estadistica": ("WHO Growth Reference 5-19 years (2007), tablas ampliadas de z-scores con L, M, S por mes de edad" if ref
                                       else "WHO Child Growth Standards (2006), tablas mensuales de z-scores con L, M, S por mes de edad"),
                       "url": url, "url_pagina": PAGINA_IMC_REF if ref else PAGINAS[ind], "licencia": LICENCIA,
                       "cita": ("Fuente: OMS, Referencia de Crecimiento 5-19 años (WHO Growth Reference 2007), tablas ampliadas L, M, S" if ref
                                else "Fuente: OMS, Patrones de Crecimiento Infantil (WHO Child Growth Standards), tablas oficiales L, M, S"),
                       "fecha_descarga": ahora, "ultima_actualizacion_fuente": actualiza,
                       "sha256": hashlib.sha256(crudo).hexdigest()},
            "filas": leer_lms(crudo, m0, m1, vig),
        })
    d = {
        "dataset": "who_crecimiento_lms",
        "descripcion": "Parámetros L, M y S de los Patrones de Crecimiento Infantil de la OMS (peso y longitud/estatura para la edad, 0 a 60 meses; IMC para la edad, 0 a 228 meses; por sexo).",
        "unidad": "peso en kg; longitud/estatura en cm; IMC en kg/m²; edad en meses cumplidos",
        "notas_metodologicas": [
            "Tablas oficiales de la OMS (WHO Child Growth Standards, 2006): una fila por mes de edad con L (potencia de Box-Cox), M (mediana) y S (coeficiente de variación).",
            "Hasta los 23 meses la talla es la longitud medida tumbado; desde los 24 meses es la estatura medida de pie (la OMS usa dos tablas; la de pie da unos 0,7 cm menos en la mediana).",
            "z = ((y/M)^L - 1) / (L·S) (L distinto de 0); en peso y en IMC, el z se restringe fuera de ±3 DE según el informe técnico de la OMS (2006), pp. 301-303, y el documento «Computation of centiles and z-scores» de la Referencia 2007.",
            "IMC para la edad: meses 0 a 60 de los Patrones de Crecimiento Infantil (2006; hasta 23 meses con longitud tumbado, desde 24 con estatura de pie) y meses 61 a 228 (5 a 19 años) de la Referencia OMS 2007 (tablas ampliadas, vigencia 2007).",
        ],
        "series": series,
    }
    guardar_json(DATA / "who_crecimiento_lms.json", d)
    print("OK", len(series), "series ->", DATA / "who_crecimiento_lms.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
