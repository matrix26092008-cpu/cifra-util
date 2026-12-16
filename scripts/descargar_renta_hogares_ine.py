#!/usr/bin/env python3
"""España (INE): Atlas de Distribución de Renta de los Hogares, por municipio -> data/renta_hogares_municipios.json.

Fuente: Instituto Nacional de Estadística, operación 30325 «Atlas de distribución de renta de los hogares» (API Tempus pública,
servicios.ine.es; sin clave ni cuenta). Tablas «Indicadores de renta media y mediana»:
  - una por provincia (nivel municipios, distritos y secciones; aquí solo se guardan los MUNICIPIOS, código INE de 5 dígitos);
  - la tabla nacional/CCAA/provincias (id 53689) para comparar cada municipio con su provincia, su comunidad y el total nacional.
Indicadores (euros, último año publicado): renta neta media por persona y por hogar, renta bruta media por persona y por hogar,
media y mediana de la renta por unidad de consumo. Datos bajo secreto estadístico (municipios pequeños) = null: esas cifras NO se inventan
y los municipios sin renta neta media por hogar y por persona no tienen página.
Uso: .venv/bin/python scripts/descargar_renta_hogares_ine.py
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
API = "https://servicios.ine.es/wstempus/js/ES"
URL_OPERACION = "https://www.ine.es/dyngs/INEbase/es/operacion.htm?c=Estadistica_C&cid=1254736177088&idp=1254735976608"
URL_TABLA = "https://www.ine.es/jaxiT3/Tabla.htm?t={t}"
URL_LICENCIA = "https://www.ine.es/aviso_legal"
UA = "CifraUtil-datos/1.0 (descarga de estadisticas oficiales; sitio de calculadoras)"
MAX_INTENTOS = 3
TABLA_NACIONAL = 53689
OPERACION = 353
NOMBRE_TABLAS = "Indicadores de renta media y mediana"
INDICADORES = {
    "Renta neta media por persona": "neta_persona", "Renta neta media por hogar": "neta_hogar",
    "Renta bruta media por persona": "bruta_persona", "Renta bruta media por hogar": "bruta_hogar",
    "Media de la renta por unidad de consumo": "media_uc", "Mediana de la renta por unidad de consumo": "mediana_uc",
}
VAR_NACIONAL, VAR_CCAA, VAR_PROVINCIA = 349, 70, 115


def bajar(url: str, intentos: int = MAX_INTENTOS) -> tuple[object, str]:
    if urlparse(url).hostname != HOST:
        raise RuntimeError(f"Dominio no permitido: {url}")
    ultimo = None
    for intento in range(1, intentos + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=180) as r:
                crudo = r.read()
            return json.loads(crudo.decode("utf-8")), hashlib.sha256(crudo).hexdigest()
        except Exception as e:  # noqa: BLE001
            ultimo = e
            time.sleep(2 * intento)
    raise RuntimeError(f"No se pudo descargar {url}: {ultimo}")


def indicador(nombre: str) -> str | None:
    """«Abengibre. Dato base. Renta neta media por persona. » -> «neta_persona»."""
    for k, v in INDICADORES.items():
        if nombre.rstrip(" .").endswith(". Dato base. " + k):
            return v
    return None


def valor(serie: dict, anio: int):
    d = [x for x in serie["Data"] if x["Anyo"] == anio]
    if len(d) > 1:
        raise RuntimeError(f"{serie['COD']}: más de un dato de {anio}")
    if not d:
        return None  # el INE no publica ese año para esta unidad
    d = d[0]
    return None if d.get("Secreto") or d.get("Valor") is None else float(d["Valor"])


def recoger(datos: list, municipios: dict, t: int, anios: set) -> None:
    for s in datos:
        meta = s["MetaData"][0]
        if meta["FK_Variable"] != 19 or len(meta["Codigo"]) != 5:
            continue  # distritos y secciones censales: fuera
        k = indicador(s["Nombre"])
        if k is None:
            continue
        cod = meta["Codigo"]
        anios.update(x["Anyo"] for x in s["Data"])
        m = municipios.setdefault(cod, {"codigo": cod, "nombre": meta["Nombre"], "provincia": cod[:2], "tabla": t, "_s": {}})
        m["_s"][k] = s


def main() -> int:
    tablas, _ = bajar(f"{API}/TABLAS_OPERACION/{OPERACION}")
    ids = sorted(t["Id"] for t in tablas if t["Nombre"] == NOMBRE_TABLAS and t["Codigo"].endswith("DIST-SECC-MUN"))
    print(f"{len(ids)} tablas municipales")
    municipios, sha, ultimos, anios, restringidas = {}, {}, {}, set(), []
    for i, t in enumerate(ids, 1):
        datos, h = bajar(f"{API}/DATOS_TABLA/{t}?nult=1&tip=M")
        sha[t] = h
        ultimos[t] = [x["Ultima_Modificacion"] for x in tablas if x["Id"] == t][0]
        if not isinstance(datos, list):
            restringidas.append(t)  # «No puede mostrarse por restricciones de volumen»: provincia con demasiadas secciones censales
            print(f"  {i}/{len(ids)} tabla {t}: {str(datos)[:70]} (se pide municipio a municipio)", flush=True)
            continue
        recoger(datos, municipios, t, anios)
        print(f"  {i}/{len(ids)} tabla {t}: {len(municipios)} municipios acumulados", flush=True)
    print(f"Provincias cubiertas por las tablas provinciales: {len({c[:2] for c in municipios})} de 52", flush=True)
    # Tablas grandes: se piden solo los municipios (filtro por unidad territorial), en bloques, y se comprueba que la tabla los contiene
    for t in restringidas:
        grupos, _ = bajar(f"{API}/GRUPOS_TABLA/{t}")
        g = next(x["Id"] for x in grupos if x["Nombre"] == "Unidades territoriales")
        vals, _ = bajar(f"{API}/VALORES_GRUPOSTABLA/{t}/{g}")
        ids_mun = [v for v in vals if v["FK_Variable"] == 19]
        # la tabla restringida solo cubre una provincia: se prueba con un municipio de cada una y se quedan las que responden
        for pv in sorted({v["Codigo"][:2] for v in ids_mun}):
            if any(c.startswith(pv) for c in municipios):
                continue  # ya cubierta por su tabla provincial
            lote = [v for v in ids_mun if v["Codigo"].startswith(pv)]
            for j in range(0, len(lote), 40):
                q = "&".join(f"tv=19:{v['Id']}" for v in lote[j:j + 40])
                try:
                    datos, h = bajar(f"{API}/DATOS_TABLA/{t}?nult=1&tip=M&{q}", intentos=1)
                except RuntimeError:
                    datos = None  # HTTP 500: ese municipio no está en esta tabla
                if isinstance(datos, list):
                    recoger(datos, municipios, t, anios)
            print(f"  tabla {t}: provincia {pv} -> {sum(1 for c in municipios if c.startswith(pv))} municipios", flush=True)
    if len(anios) != 1:
        raise SystemExit(f"Años distintos en las tablas: {sorted(anios)}")
    anio = anios.pop()
    for m in municipios.values():
        ser = m.pop("_s")
        for k in INDICADORES.values():
            m[k] = valor(ser[k], anio) if k in ser else None
    tabla_de_prov = {}
    for m in municipios.values():
        tabla_de_prov.setdefault(m["provincia"], m["tabla"])
    nac, sha_nac = bajar(f"{API}/DATOS_TABLA/{TABLA_NACIONAL}?nult=1&tip=M")
    nacional, ccaa, prov = {}, {}, {}
    for s in nac:
        k = indicador(s["Nombre"])
        meta = s["MetaData"][0]
        if k is None:
            continue
        v = valor(s, anio)
        if meta["FK_Variable"] == VAR_NACIONAL:
            nacional[k] = v
        elif meta["FK_Variable"] == VAR_CCAA:
            ccaa.setdefault(meta["Codigo"], {"nombre": meta["Nombre"]})[k] = v
        elif meta["FK_Variable"] == VAR_PROVINCIA:
            prov.setdefault(meta["Codigo"], {"nombre": meta["Nombre"]})[k] = v
    if len(prov) != 52 or len(ccaa) != 19 or len(nacional) != 6:
        raise SystemExit(f"Tabla nacional incompleta: {len(prov)} provincias, {len(ccaa)} CCAA, {len(nacional)} indicadores nacionales")
    nacional["periodo"] = str(anio)
    for x in list(ccaa.values()) + list(prov.values()) + list(municipios.values()):
        x["periodo"] = str(anio)  # cada bloque de cifras lleva su periodo (lo exige scripts/validar_datos.py)
    hoy = dt.date.today().isoformat()
    lista = sorted(municipios.values(), key=lambda m: m["codigo"])
    for p in prov.values():
        p["tabla"] = None
    for cod, t in tabla_de_prov.items():
        prov[cod]["tabla"] = t
    guardar_json(DATA / "renta_hogares_municipios.json", {
        "dataset": "renta_hogares_municipios",
        "descripcion": f"España: renta de los hogares por municipio, provincia, comunidad autónoma y total nacional (Atlas de distribución de renta de los hogares, INE, renta del año {anio}).",
        "unidad": "euros por año", "moneda": "EUR", "anio": anio, "periodo": str(anio),
        "notas_metodologicas": [
            "Renta neta = ingresos tras impuestos y cotizaciones; bruta = antes. «Por persona» divide entre todas las personas residentes; «por hogar» entre los hogares; "
            "«por unidad de consumo» usa la escala de la OCDE modificada (mediana y media).",
            "Atlas basado íntegramente en registros administrativos (AEAT y haciendas forales de Navarra y País Vasco): no es una encuesta.",
            "null = dato bajo secreto estadístico por el tamaño de la unidad territorial (el INE lo oculta); no se estima ni se inventa.",
            "El año es el de la renta (ejercicio fiscal), no el de la publicación.",
        ],
        "fuente": {
            "organismo": "Instituto Nacional de Estadística (INE)",
            "operacion": "Atlas de distribución de renta de los hogares (operación 30325)",
            "estadistica": "Atlas de distribución de renta de los hogares: indicadores de renta media y mediana por municipio",
            "url": URL_TABLA.format(t=TABLA_NACIONAL), "url_pagina": URL_OPERACION,
            "url_tabla_provincia": URL_TABLA.format(t="{t}"),
            "licencia": URL_LICENCIA, "licencia_nombre": "Aviso legal del INE: reutilización de la información citando al INE como fuente",
            "cita": f"Fuente: Instituto Nacional de Estadística (INE), Atlas de distribución de renta de los hogares {anio}",
            "fecha_descarga": hoy, "ultima_actualizacion_fuente": dt.datetime.strptime(
                ultimos[min(ultimos)][4:10] + " " + ultimos[min(ultimos)][-4:], "%b %d %Y").date().isoformat(),
            "sha256_tablas": {str(t): h for t, h in sorted(sha.items())}, "sha256_tabla_nacional": sha_nac,
        },
        "nacional": nacional, "ccaa": dict(sorted(ccaa.items())), "provincias": dict(sorted(prov.items())),
        "municipios": lista,
    }, compacto=True)
    n_ok = sum(1 for m in lista if m["neta_hogar"] is not None and m["neta_persona"] is not None)
    print(f"Atlas de renta {anio}: {len(lista)} municipios ({n_ok} con renta neta por hogar y por persona), 52 provincias, 19 CCAA")
    return 0


if __name__ == "__main__":
    sys.exit(main())
