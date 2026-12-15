#!/usr/bin/env python3
"""Francia: mediana de precio de vivienda (EUR/m2) por departamento y por municipio, a partir de DVF.

Fuente: DGFiP, "Demandes de valeurs foncières" (DVF), versión geolocalizada publicada por Etalab en
files.data.gouv.fr (geo-dvf). Licencia Ouverte / Open Licence Etalab 2.0.
La mediana es CÁLCULO PROPIO de este script sobre los registros oficiales (no una cifra publicada por la DGFiP).

Filtrado (documentado también en los metadatos del JSON de salida):
  - nature_mutation == 'Vente' (se excluyen VEFA, adjudicaciones, expropiaciones, permutas, etc.).
  - mutación con una sola disposición (numero_disposition único) y valeur_fonciere > 0.
  - exactamente UNA fila de local principal (type_local Maison o Appartement); se aceptan filas de
    'Dépendance' y de terreno (el precio las incluye). Mutaciones con varios locales principales o con un
    local industrial/comercial se descartan (no se puede repartir el precio).
  - surface_reelle_bati >= 9 m2 y precio/m2 entre 100 y 30000 EUR/m2 (descarta errores evidentes de grabación).
  - Año = último año completo disponible (por defecto el año más reciente con fichero cuyas fechas llegan a diciembre).
  - Municipios: mínimo 20 transacciones válidas por tipo (appartement/maison).
Cobertura: DVF no incluye Alsacia-Mosela (57, 67, 68) ni Mayotte.

Uso: .venv/bin/python scripts/descargar_intl_francia.py [--anio 2025] [--min-municipio 20]
"""
from __future__ import annotations

import argparse
import csv
import gzip
import json
import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun_intl import DATA, RAW_INTL, ahora, bajar, guardar_json  # noqa: E402

URL_BASE = "https://files.data.gouv.fr/geo-dvf/latest/csv/{anio}/full.csv.gz"
URL_PAGINA = "https://www.data.gouv.fr/datasets/demandes-de-valeurs-foncieres-geolocalisees/"
URL_PAGINA_DGFIP = "https://www.data.gouv.fr/datasets/demandes-de-valeurs-foncieres/"
URL_LICENCIA = "https://www.etalab.gouv.fr/licence-ouverte-open-licence/"
URL_DEPS = "https://geo.api.gouv.fr/departements"
LOCALES = {"Maison": "maison", "Appartement": "appartement"}
PPM_MIN, PPM_MAX, SUP_MIN = 100, 30000, 9


def procesar(ruta: Path):
    """Recorre el CSV (filas de una mutación contiguas) y devuelve (por_dep, por_com, nombres_com, stats)."""
    por_dep, por_com, nombres = {}, {}, {}
    st = {"filas": 0, "mutaciones": 0, "ventas": 0, "con_un_local_principal": 0, "validas": 0}

    def cierra(filas):
        if not filas:
            return
        st["mutaciones"] += 1
        f0 = filas[0]
        if f0["nature_mutation"] != "Vente":
            return
        st["ventas"] += 1
        if len({f["numero_disposition"] for f in filas}) != 1:
            return
        try:
            valor = float(f0["valeur_fonciere"])
        except ValueError:
            return
        if valor <= 0:
            return
        principales = [f for f in filas if f["type_local"] in ("Maison", "Appartement",
                                                                "Local industriel. commercial ou assimilé")]
        if len(principales) != 1 or principales[0]["type_local"] not in LOCALES:
            return
        st["con_un_local_principal"] += 1
        f = principales[0]
        try:
            sup = float(f["surface_reelle_bati"])
        except ValueError:
            return
        if sup < SUP_MIN:
            return
        ppm = valor / sup
        if not (PPM_MIN <= ppm <= PPM_MAX):
            return
        tipo = LOCALES[f["type_local"]]
        dep, com = f["code_departement"], f["code_commune"]
        if not dep or not com:
            return
        st["validas"] += 1
        por_dep.setdefault((dep, tipo), []).append(ppm)
        por_com.setdefault((com, tipo), []).append(ppm)
        nombres[com] = (f["nom_commune"], dep)

    with gzip.open(ruta, "rt", encoding="utf-8", newline="") as fh:
        rd = csv.DictReader(fh)
        actual, filas = None, []
        for fila in rd:
            st["filas"] += 1
            if fila["id_mutation"] != actual:
                cierra(filas)
                actual, filas = fila["id_mutation"], []
            filas.append(fila)
        cierra(filas)
    return por_dep, por_com, nombres, st


def nombres_departamentos() -> dict:
    """Nombres oficiales (API Géo, Etalab/INSEE). Si la API no responde (corta a veces la conexión) se
    reutilizan los de la caché o, en su defecto, los del JSON generado en una ejecución anterior."""
    ruta = RAW_INTL / "francia_departamentos_geo_api.json"
    try:
        bajar(URL_DEPS, ruta)
        return {d["code"]: d["nom"] for d in json.loads(ruta.read_text(encoding="utf-8"))}
    except Exception as e:  # noqa: BLE001
        previo = DATA / "intl_francia_precio_m2_departamentos.json"
        if not previo.exists():
            raise RuntimeError(f"No se pudieron obtener los nombres de departamentos y no hay JSON previo: {e}")
        print(f"AVISO: API Géo no disponible ({e}); se reutilizan los nombres del JSON previo.", file=sys.stderr)
        return {d["zona"]: d["nombre"] for d in json.loads(previo.read_text(encoding="utf-8"))["departamentos"]}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--anio", type=int, default=2025, help="último año COMPLETO disponible en DVF")
    ap.add_argument("--min-municipio", type=int, default=20)
    ap.add_argument("--forzar", action="store_true", help="volver a descargar aunque exista en caché")
    a = ap.parse_args()

    url = URL_BASE.format(anio=a.anio)
    ruta = RAW_INTL / f"francia_dvf_{a.anio}_full.csv.gz"
    meta = bajar(url, ruta, forzar=a.forzar)
    por_dep, por_com, nombres, st = procesar(ruta)
    nom_dep = nombres_departamentos()
    periodo = str(a.anio)

    fuente = {
        "organismo": "Direction générale des Finances publiques (DGFiP), datos geolocalizados y publicados por Etalab",
        "estadistica": "Demandes de valeurs foncières (DVF) géolocalisées",
        "url": url,
        "url_pagina": URL_PAGINA,
        "url_pagina_dgfip": URL_PAGINA_DGFIP,
        "licencia": URL_LICENCIA,
        "licencia_nombre": "Licence Ouverte / Open Licence Etalab 2.0 (reutilización libre con atribución)",
        "cita": "Origen de los datos: DGFiP, Demandes de valeurs foncières (DVF), vía data.gouv.fr (Etalab)",
        "fecha_descarga": meta["fecha_descarga"][:10],
        "ultima_modificacion_fichero": meta.get("last_modified"),
        "sha256": meta["sha256"],
    }
    comun = {
        "unidad": "euros por m2 de superficie construida (surface_reelle_bati)",
        "moneda": "EUR",
        "periodo": periodo,
        "estadistico": "mediana de precio/m2 de transacciones individuales (valeur_fonciere / surface_reelle_bati)",
        "calculo_propio": True,
        "notas_metodologicas": [
            "CÁLCULO PROPIO a partir de los registros oficiales DVF: la DGFiP no publica esta mediana.",
            "Son precios de venta reales registrados ante notario (no valoraciones ni precios de anuncio), año natural " + periodo + ".",
            "Filtrado: solo nature_mutation='Vente' (sin VEFA ni subastas); una sola disposición; valeur_fonciere>0; "
            "exactamente un local principal (Maison o Appartement) por mutación (se admiten dependencias y terreno anexos, "
            "cuyo valor va incluido en el precio); superficie construida >= 9 m2; precio entre 100 y 30000 EUR/m2.",
            "El precio de una casa (maison) incluye el terreno. La superficie es la construida (no la Carrez).",
            "DVF no cubre Alsacia-Mosela (departamentos 57, 67 y 68) ni Mayotte.",
            f"Recuento de filtrado ({periodo}): {st['filas']} filas, {st['mutaciones']} mutaciones, {st['ventas']} ventas, "
            f"{st['con_un_local_principal']} con un único local principal (maison/appartement), {st['validas']} válidas tras filtros.",
        ],
        "fuente_nombres_departamentos": URL_DEPS + " (API Géo, Etalab/INSEE, Licence Ouverte)",
    }

    def bloque(lista, minimo=0):
        if len(lista) < minimo:
            return None
        return {"periodo": periodo, "mediana_eur_m2": int(round(statistics.median(lista))), "n_transacciones": len(lista)}

    deps = []
    for dep in sorted({d for d, _ in por_dep}):
        reg = {"zona": dep, "nombre": nom_dep.get(dep, dep)}
        for tipo in ("appartement", "maison"):
            reg[tipo] = bloque(por_dep.get((dep, tipo), []), 1)
        deps.append(reg)
    guardar_json(DATA / "intl_francia_precio_m2_departamentos.json", {
        "dataset": "intl_francia_precio_m2_departamentos",
        "descripcion": "Francia: mediana de precio de venta de vivienda (EUR/m2) por departamento, appartement y maison.",
        "periodo": periodo,
        "fuente": fuente, **comun,
        "departamentos": deps,
    })

    coms = []
    for com in sorted({c for c, _ in por_com}):
        reg = {"zona": com, "nombre": nombres[com][0], "departamento": nombres[com][1]}
        for tipo in ("appartement", "maison"):
            reg[tipo] = bloque(por_com.get((com, tipo), []), a.min_municipio)
        if reg["appartement"] or reg["maison"]:
            coms.append(reg)
    guardar_json(DATA / "intl_francia_precio_m2_municipios.json", {
        "dataset": "intl_francia_precio_m2_municipios",
        "descripcion": f"Francia: mediana de precio de venta de vivienda (EUR/m2) por municipio (commune INSEE), "
                       f"solo con >= {a.min_municipio} transacciones válidas por tipo.",
        "periodo": periodo,
        "minimo_transacciones_texto": f"{a.min_municipio} transacciones válidas por tipo y municipio",
        "fuente": fuente, **comun,
        "municipios": coms,
    }, compacto=True)
    print(f"Departamentos: {len(deps)}; municipios: {len(coms)}; stats: {st}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
