"""Páginas de datos de otros países (y de renta de España) para la fábrica: Francia (DVF 2025 por commune), EE. UU. (Census ACS por condado)
y renta de los hogares por municipio de España (INE).

Solo lee data/intl_*.json (ya descargados y validados) y calcula con ellos; no inventa ninguna cifra.
  - Francia (idioma «fr»): «Prix immobilier au m² à <commune> (<département>) — DVF 2025». Una página por commune con
    mediana de precio/m² de appartement y/o maison (el dato solo existe con ≥ 20 ventas por tipo).
  - EE. UU. (idioma «en-us»): «Median home value in <County>, <State>». Una página por condado con valor mediano
    declarado (ACS 5 años, tabla B25077); los 5 condados sin estimación no tienen página.
Aquí viven: el catálogo de temas, la ficha de datos de cada página, sus cifras citables, el SEO (h1, <title>,
meta description) y los índices por département / estado.
  - EE. UU., más tipos con la misma tabla ACS 5 años por condado: «alquiler_us_condado» (B25064, alquiler bruto mediano, /en-us/median-rent/)
    y «renta_us_condado» (B19013, renta mediana de los hogares, /en-us/median-income/). Con comparación con el estado y con el total de EE. UU.
  - España, «renta_es_municipio» (/renta-media/<slug>/): Atlas de distribución de renta de los hogares del INE por municipio, comparado con su
    provincia, su comunidad y el total nacional.
Categoría de los temas: «vivienda» (como las españolas), con su tipo propio (vivienda_fr_municipio, vivienda_us_condado, alquiler_us_condado,
renta_us_condado, renta_es_municipio), para que cuenten en el panel y en el despacho igual que el resto.
"""
from __future__ import annotations

import email.utils
import re
from functools import lru_cache

from fabrica_comun import RAIZ, leer_json, normaliza

import idiomas

DATA = RAIZ / "data"
TIPO_FR = "vivienda_fr_municipio"
TIPO_US = "vivienda_us_condado"
TIPO_ALQ = "alquiler_us_condado"
TIPO_REN = "renta_us_condado"
TIPO_RME = "renta_es_municipio"
TIPOS_US = (TIPO_US, TIPO_ALQ, TIPO_REN)
TIPOS = (TIPO_FR, TIPO_US, TIPO_ALQ, TIPO_REN, TIPO_RME)
LOC_DE_TIPO = {TIPO_FR: "fr", TIPO_US: "en-us", TIPO_ALQ: "en-us", TIPO_REN: "en-us", TIPO_RME: "es"}
# Tablas ACS 5 años por condado de los dos tipos nuevos de EE. UU. (las descarga scripts/descargar_intl_eeuu_alquiler_renta.py)
METRICAS_US = {
    TIPO_ALQ: {"metrica": "rent", "fichero": "intl_eeuu_alquiler_condados.json", "id": "alq-us", "slug": "median-rent", "titulo": "Median gross rent in {n}"},
    TIPO_REN: {"metrica": "income", "fichero": "intl_eeuu_renta_condados.json", "id": "ren-us", "slug": "median-income", "titulo": "Median household income in {n}"},
}
TIPOS_FR = ("appartement", "maison")
# Dominios de las fuentes oficiales de estos dos países (data.gouv.fr/Etalab-DGFiP y Census Bureau). Los usa el robot (estación 6)
# solo para las páginas de estos tipos; no sustituyen a «robot.dominios_oficiales» de config.json (que sigue mandando en España).
DOMINIOS_OFICIALES_INTL = {"files.data.gouv.fr", "www.data.gouv.fr", "data.gouv.fr", "www2.census.gov", "www.census.gov", "census.gov",
                           "www.ine.es", "ine.es", "servicios.ine.es"}


def es_intl(tema: dict) -> bool:
    return (tema or {}).get("tipo") in TIPOS


def metrica(f: dict) -> str:
    """Qué cifra principal tiene una ficha de condado de EE. UU.: «home_value» (B25077), «rent» (B25064) o «income» (B19013)."""
    return f.get("metrica") or "home_value"


def slug(s: str) -> str:
    return re.sub(r"-+", "-", normaliza(s).replace(" ", "-")).strip("-")


def _fecha_http(s: str | None) -> str | None:
    """«Mon, 18 May 2026 13:14:16 GMT» -> «2026-05-18»."""
    if not s:
        return None
    try:
        return email.utils.parsedate_to_datetime(s).date().isoformat()
    except (TypeError, ValueError):
        return None


def _fuente(f: dict, fid: str, extra: dict | None = None) -> dict:
    out = {"id": fid, "organismo": f["organismo"], "operacion": f["estadistica"], "url": f["url"], "url_pagina": f["url_pagina"],
           "licencia": f.get("licencia"), "licencia_nombre": f.get("licencia_nombre"), "cita": f["cita"],
           "fecha_descarga": f["fecha_descarga"], "ultima_actualizacion_fuente": _fecha_http(f.get("ultima_modificacion_fichero"))}
    out.update(extra or {})
    return out


def pct(a: float, b: float) -> float:
    return round((a / b - 1) * 100 + (1e-9 if a >= b else -1e-9), 1)


def puesto(valores: dict, clave) -> dict:
    """Puesto (1 = el mayor valor; los empates comparten puesto) de `clave` entre los valores dados."""
    v = valores[clave]
    return {"valor": 1 + sum(1 for x in valores.values() if x > v), "de": len(valores)}


# ------------------------------------------------------------------ carga
@lru_cache(maxsize=1)
def cargar_fr() -> dict:
    mu = leer_json(DATA / "intl_francia_precio_m2_municipios.json")
    de = leer_json(DATA / "intl_francia_precio_m2_departamentos.json")
    munis = {m["zona"]: m for m in mu["municipios"] if m.get("appartement") or m.get("maison")}
    deps = {d["zona"]: d for d in de["departamentos"]}
    por_dep: dict[str, dict[str, dict]] = {}
    for z, m in munis.items():
        por_dep.setdefault(m["departamento"], {})[z] = m
    return {"munis": munis, "deps": deps, "por_dep": por_dep, "periodo": mu["periodo"],
            "fuente": _fuente(mu["fuente"], "dvf_municipios", {"tabla": f"DVF {mu['periodo']}: mediana del precio por m² (cálculo propio de la fábrica con los registros oficiales)"}),
            "fuente_dep": _fuente(de["fuente"], "dvf_departamentos"), "periodo_dep": de["periodo"],
            "minimo": 20}


@lru_cache(maxsize=1)
def cargar_us() -> dict:
    co = leer_json(DATA / "intl_eeuu_valor_vivienda_condados.json")
    es = leer_json(DATA / "intl_eeuu_valor_vivienda_estados.json")
    t5 = es["tablas"]["acs_5_anos"]
    condados = {c["zona"]: c for c in co["condados"] if c.get("valor") is not None}
    estados = {e["zona"]: e for e in t5["estados"] if e.get("valor") is not None}
    por_estado: dict[str, dict[str, dict]] = {}
    for z, c in condados.items():
        por_estado.setdefault(c["estado"], {})[z] = c
    return {"condados": condados, "estados": estados, "por_estado": por_estado,
            "fuente": _fuente(co["fuente"], "acs5_condados", {"tabla": "B25077 Median Value (Dollars) for Owner-Occupied Housing Units, ACS 5-Year 2020-2024, by county"}),
            "fuente_est": _fuente(t5["fuente"], "acs5_estados", {"tabla": "B25077 Median Value (Dollars) for Owner-Occupied Housing Units, ACS 5-Year 2020-2024, by state"}),
            "n_sin_dato": sum(1 for c in co["condados"] if c.get("valor") is None)}


@lru_cache(maxsize=4)
def cargar_us_m(tipo: str) -> dict:
    """Condados, estados y total nacional de una tabla ACS 5 años de METRICAS_US (alquiler B25064 / renta B19013)."""
    cfg = METRICAS_US[tipo]
    d = leer_json(DATA / cfg["fichero"])
    condados = {c["zona"]: c for c in d["condados"] if c.get("valor") is not None}
    estados = {e["zona"]: e for e in d["estados"] if e.get("valor") is not None}
    por_estado: dict[str, dict[str, dict]] = {}
    for z, c in condados.items():
        por_estado.setdefault(c["estado"], {})[z] = c
    return {"condados": condados, "estados": estados, "por_estado": por_estado, "pais": d["pais"],
            "fuente": _fuente(d["fuente"], "acs5", {"tabla": d["tabla"] + ", ACS 5-Year 2020-2024, by county, state and for the United States"}),
            "n_sin_dato": sum(1 for c in d["condados"] if c.get("valor") is None)}


@lru_cache(maxsize=1)
def cargar_renta_es() -> dict:
    """Atlas de distribución de renta de los hogares (INE) por municipio, provincia, comunidad y total nacional."""
    d = leer_json(DATA / "renta_hogares_municipios.json")
    munis = {m["codigo"]: m for m in d["municipios"] if m.get("neta_persona") is not None and m.get("neta_hogar") is not None}
    por_prov: dict[str, dict[str, dict]] = {}
    for z, m in munis.items():
        por_prov.setdefault(m["provincia"], {})[z] = m
    f = d["fuente"]
    act = f.get("ultima_actualizacion_fuente")
    base = {"organismo": f["organismo"], "operacion": f["estadistica"], "url_pagina": f["url_pagina"], "licencia": f["licencia"],
            "licencia_nombre": f["licencia_nombre"], "cita": f["cita"], "fecha_descarga": f["fecha_descarga"], "ultima_actualizacion_fuente": act}
    return {"munis": munis, "por_prov": por_prov, "nacional": d["nacional"], "ccaa": d["ccaa"], "provincias": d["provincias"], "anio": d["anio"],
            "periodo": str(d["anio"]), "base_fuente": base, "url_tabla_prov": f["url_tabla_provincia"], "url_nacional": f["url"],
            "n_sin_dato": len(d["municipios"]) - len(munis)}


def _fuente_renta_es(R: dict, tabla: int | None) -> dict:
    out = dict(R["base_fuente"], id="atlas_municipios" if tabla else "atlas_territorios")
    out["url"] = R["url_tabla_prov"].format(t=tabla) if tabla else R["url_nacional"]
    out["tabla"] = ("Tabla de indicadores de renta media y mediana por municipio, distrito y sección de la provincia (solo se usan los municipios)" if tabla
                    else "Tabla de indicadores de renta media y mediana: total nacional, comunidades autónomas y provincias")
    return out


@lru_cache(maxsize=1)
def _territorio_ine() -> dict:
    """Provincia INE (2 dígitos) -> {nombre provincia, nombre y código INE de su comunidad} y población municipal (solo los >25.000 hab.)."""
    te = leer_json(DATA / "territorio.json")
    zonas = {z["id"]: z for z in te["zonas"]}
    prov = {}
    for z in te["zonas"]:
        if z["tipo"] == "provincia":
            ca = zonas[z["ccaa"]]
            prov[z["codigo_ine"]] = {"nombre": z["nombre"], "ccaa": ca["codigo_ine"], "nombre_ccaa": ca["nombre"]}
    pob = {m["codigo"]: (m.get("poblacion") or {}).get("valor") for m in te["tablas"]["poblacion"]["municipios"]}
    return {"prov": prov, "pob": pob}


# ------------------------------------------------------------------ catálogo
def titulo_fr(nombre: str, dep: str, anio: str = "2025") -> str:
    return f"Prix immobilier au m² à {nombre} ({dep}) — DVF {anio}"


def titulo_us(nombre: str) -> str:
    return f"Median home value in {nombre}"


def titulo_renta_es(nombre: str, provincia: str, anio) -> str:
    return f"Renta media de los hogares en {nombre} ({provincia}): Atlas INE {anio}"


@lru_cache(maxsize=1)
def _catalogo_intl() -> dict:
    out = {}
    F = cargar_fr()
    cnt = {}
    for z, m in F["munis"].items():
        cnt[(slug(m["nombre"]), m["departamento"])] = cnt.get((slug(m["nombre"]), m["departamento"]), 0) + 1
    for z, m in F["munis"].items():
        dep = m["departamento"]
        sm = slug(m["nombre"])
        sl = f"prix-immobilier-m2-{sm}-{dep.lower()}" + (f"-{z}" if cnt[(sm, dep)] > 1 else "")
        trans = sum((m.get(k) or {}).get("n_transacciones", 0) for k in TIPOS_FR)
        nd = F["deps"][dep]["nombre"]
        out[f"viv-fr-{z}"] = {
            "id": f"viv-fr-{z}", "categoria": "vivienda", "tipo": TIPO_FR, "zona": z, "nombre_zona": m["nombre"],
            "departamento": dep, "nombre_departamento": nd, "slug": sl, "terminos_zona": [], "idioma": "fr", "pais": "FR",
            "titulo_provisional": titulo_fr(m["nombre"], nd), "peso": float(trans),
        }
    U = cargar_us()
    for z, c in U["condados"].items():
        nombre = c["nombre"]
        cond, _, est = nombre.rpartition(", ")
        out[f"viv-us-{z}"] = {
            "id": f"viv-us-{z}", "categoria": "vivienda", "tipo": TIPO_US, "zona": z, "nombre_zona": nombre,
            "condado": cond, "estado": c["estado"], "nombre_estado": est,
            "slug": f"median-home-value-{slug(nombre)}", "terminos_zona": [], "idioma": "en-us", "pais": "US",
            "titulo_provisional": titulo_us(nombre),
            # más precisión relativa del dato = condado con más muestra (orden objetivo, sin población en los datos)
            "peso": (c["valor"] / c["margen_error_90"]) if c.get("margen_error_90") else 0.0,
        }
    for tipo, cfg in METRICAS_US.items():
        for z, c in cargar_us_m(tipo)["condados"].items():
            nombre = c["nombre"]
            cond, _, est = nombre.rpartition(", ")
            out[f"{cfg['id']}-{z}"] = {
                "id": f"{cfg['id']}-{z}", "categoria": "vivienda", "tipo": tipo, "zona": z, "nombre_zona": nombre,
                "condado": cond, "estado": c["estado"], "nombre_estado": est,
                "slug": f"{cfg['slug']}-{slug(nombre)}", "terminos_zona": [], "idioma": "en-us", "pais": "US",
                "titulo_provisional": cfg["titulo"].format(n=nombre),
                "peso": (c["valor"] / c["margen_error_90"]) if c.get("margen_error_90") else 0.0,
            }
    if not (DATA / "renta_hogares_municipios.json").exists():  # aún sin descargar: el tipo no existe (no se inventa nada)
        return out
    from catalogo import nombre_para_slug
    R, T = cargar_renta_es(), _territorio_ine()
    cnt: dict[str, int] = {}
    for z, m in R["munis"].items():
        cnt[slug(nombre_para_slug(m["nombre"]))] = cnt.get(slug(nombre_para_slug(m["nombre"])), 0) + 1
    for z, m in R["munis"].items():
        nom = nombre_para_slug(m["nombre"])
        sm = slug(nom)
        prov = T["prov"][m["provincia"]]["nombre"]
        out[f"renta-{z}"] = {
            "id": f"renta-{z}", "categoria": "vivienda", "tipo": TIPO_RME, "zona": z, "nombre_zona": nom,
            "provincia": m["provincia"], "nombre_provincia": prov, "slug": f"renta-hogares-{sm}" + (f"-{slug(prov)}" if cnt[sm] > 1 else ""),
            "terminos_zona": [], "idioma": "es", "pais": "ES", "titulo_provisional": titulo_renta_es(nom, prov, R["anio"]),
            "peso": float(T["pob"].get(z) or 0),
        }
    return out


def temas_intl() -> dict:
    """Temas del catálogo de ambos países (copias: quien los reciba puede modificarlos)."""
    return {k: dict(v) for k, v in _catalogo_intl().items()}


def slug_indice_depto(codigo: str, nombre: str) -> str:
    return f"departement-{slug(nombre)}-{codigo.lower()}"


def slug_indice_estado(nombre: str) -> str:
    return f"state-{slug(nombre)}"


def slug_indice_provincia(codigo: str, nombre: str) -> str:
    return f"provincia-{slug(nombre)}-{codigo}"


# ------------------------------------------------------------------ fichas
def _vecinos(ordenados: list[tuple[str, float, str]], zona: str) -> tuple[dict | None, dict | None]:
    """Commune/condado inmediatamente por encima y por debajo en el ranking (lista [(zona, valor, nombre)] de mayor a menor)."""
    i = next(k for k, x in enumerate(ordenados) if x[0] == zona)
    f = lambda x: None if x is None else {"nombre": x[2], "valor": x[1]}  # noqa: E731
    return f(ordenados[i - 1] if i > 0 else None), f(ordenados[i + 1] if i + 1 < len(ordenados) else None)


def ficha_fr(zona: str) -> dict:
    F = cargar_fr()
    m = F["munis"][zona]
    dep = m["departamento"]
    d = F["deps"][dep]
    ficha = {"zona": zona, "tipo": "fr_municipio", "idioma": "fr", "nombre": m["nombre"], "departamento": dep,
             "nombre_departamento": d["nombre"], "periodo": F["periodo"], "tipos": {}, "orden_tipos": []}
    for k in TIPOS_FR:
        x = m.get(k)
        if not x:
            continue
        dd = d.get(k)
        comm = {z: (mm[k]["mediana_eur_m2"]) for z, mm in F["por_dep"][dep].items() if mm.get(k)}
        todas = {z: mm[k]["mediana_eur_m2"] for z, mm in F["munis"].items() if mm.get(k)}
        nombres = {z: mm["nombre"] for z, mm in F["munis"].items()}
        orden = sorted(((z, v, nombres[z]) for z, v in comm.items()), key=lambda t: (-t[1], t[2]))
        arriba, abajo = _vecinos(orden, zona)
        deps_vals = {c: dx[k]["mediana_eur_m2"] for c, dx in F["deps"].items() if dx.get(k)}
        t = {"valor": x["mediana_eur_m2"], "n_transacciones": x["n_transacciones"],
             "puesto_departamento": puesto(comm, zona), "puesto_francia": puesto(todas, zona),
             "mas_cara": {"nombre": orden[0][2], "valor": orden[0][1]}, "mas_barata": {"nombre": orden[-1][2], "valor": orden[-1][1]},
             "es_la_mas_cara": orden[0][0] == zona, "es_la_mas_barata": orden[-1][0] == zona,
             "arriba": arriba, "abajo": abajo}
        if dd:
            t.update({"valor_departamento": dd["mediana_eur_m2"], "n_transacciones_departamento": dd["n_transacciones"],
                      "dif_departamento_pct": pct(x["mediana_eur_m2"], dd["mediana_eur_m2"]),
                      "puesto_del_departamento": puesto(deps_vals, dep)})
        ficha["tipos"][k] = t
        ficha["orden_tipos"].append(k)
    a, ma = ficha["tipos"].get("appartement"), ficha["tipos"].get("maison")
    if a and ma:
        ficha["maison_vs_appartement_pct"] = pct(ma["valor"], a["valor"])
    ficha["fuente_dvf"] = F["fuente"]
    ficha["fuente_dvf_departamentos"] = F["fuente_dep"]
    ficha["minimo_transacciones"] = F["minimo"]
    return ficha


def ficha_us(zona: str) -> dict:
    U = cargar_us()
    c = U["condados"][zona]
    est = U["estados"][c["estado"]]
    cond, _, nest = c["nombre"].rpartition(", ")
    grupo = U["por_estado"][c["estado"]]
    vals_est = {z: x["valor"] for z, x in grupo.items()}
    vals_pais = {z: x["valor"] for z, x in U["condados"].items()}
    orden = sorted(((z, x["valor"], x["nombre"]) for z, x in grupo.items()), key=lambda t: (-t[1], t[2]))
    arriba, abajo = _vecinos(orden, zona)
    v, mg = c["valor"], c.get("margen_error_90")
    ficha = {"zona": zona, "tipo": "us_condado", "idioma": "en-us", "nombre": c["nombre"], "nombre_condado": cond, "nombre_estado": nest,
             "estado": c["estado"], "periodo": c["periodo_detalle"], "anio_inicio": int(c["periodo_detalle"][:4]), "anio_fin": int(c["periodo"]),
             "valor": v, "margen_error_90": mg, "nivel_confianza": 90,
             "valor_estado": est["valor"], "margen_error_estado": est.get("margen_error_90"),
             "dif_estado_pct": pct(v, est["valor"]), "dif_estado_usd": abs(v - est["valor"]),
             "puesto_estado": puesto(vals_est, zona), "puesto_pais": puesto(vals_pais, zona),
             "puesto_del_estado": puesto({e: x["valor"] for e, x in U["estados"].items()}, c["estado"]),
             "condado_mas_caro": {"nombre": orden[0][2], "valor": orden[0][1]}, "condado_mas_barato": {"nombre": orden[-1][2], "valor": orden[-1][1]},
             "es_el_mas_caro": orden[0][0] == zona, "es_el_mas_barato": orden[-1][0] == zona,
             "arriba": arriba, "abajo": abajo, "n_condados_sin_dato_pais": U["n_sin_dato"]}
    if mg:
        ficha["intervalo_bajo"] = v - mg
        ficha["intervalo_alto"] = v + mg
    ficha["fuente_condados"] = U["fuente"]
    ficha["fuente_estados"] = U["fuente_est"]
    return ficha


def ficha_us_m(zona: str, tipo: str) -> dict:
    """Ficha de un condado para alquiler (B25064) o renta (B19013): misma forma que ficha_us, más la comparación con el total de EE. UU."""
    U = cargar_us_m(tipo)
    c = U["condados"][zona]
    est, pais = U["estados"][c["estado"]], U["pais"]
    cond, _, nest = c["nombre"].rpartition(", ")
    grupo = U["por_estado"][c["estado"]]
    vals_pais = {z: x["valor"] for z, x in U["condados"].items()}
    orden = sorted(((z, x["valor"], x["nombre"]) for z, x in grupo.items()), key=lambda t: (-t[1], t[2]))
    arriba, abajo = _vecinos(orden, zona)
    v, mg = c["valor"], c.get("margen_error_90")
    ficha = {"zona": zona, "tipo": "us_condado", "metrica": METRICAS_US[tipo]["metrica"], "idioma": "en-us", "nombre": c["nombre"],
             "nombre_condado": cond, "nombre_estado": nest, "estado": c["estado"], "periodo": c["periodo_detalle"],
             "anio_inicio": int(c["periodo_detalle"][:4]), "anio_fin": int(c["periodo"]),
             "valor": v, "margen_error_90": mg, "nivel_confianza": 90,
             "valor_estado": est["valor"], "margen_error_estado": est.get("margen_error_90"),
             "dif_estado_pct": pct(v, est["valor"]), "dif_estado_usd": abs(v - est["valor"]),
             "valor_pais": pais["valor"], "margen_error_pais": pais.get("margen_error_90"),
             "dif_pais_pct": pct(v, pais["valor"]), "dif_pais_usd": abs(v - pais["valor"]),
             "puesto_estado": puesto({z: x["valor"] for z, x in grupo.items()}, zona), "puesto_pais": puesto(vals_pais, zona),
             "puesto_del_estado": puesto({e: x["valor"] for e, x in U["estados"].items()}, c["estado"]),
             "condado_mas_caro": {"nombre": orden[0][2], "valor": orden[0][1]}, "condado_mas_barato": {"nombre": orden[-1][2], "valor": orden[-1][1]},
             "es_el_mas_caro": orden[0][0] == zona, "es_el_mas_barato": orden[-1][0] == zona,
             "arriba": arriba, "abajo": abajo, "n_condados_sin_dato_pais": U["n_sin_dato"]}
    if mg:
        ficha["intervalo_bajo"] = v - mg
        ficha["intervalo_alto"] = v + mg
    ficha["fuente_condados"] = U["fuente"]
    return ficha


RENTA_ES_CLAVES = ("neta_persona", "neta_hogar")  # las dos cifras principales de la página
RENTA_ES_EXTRA = ("bruta_persona", "bruta_hogar", "media_uc", "mediana_uc")


def ficha_renta_es(zona: str) -> dict:
    """Ficha de un municipio de España con el Atlas de renta del INE: renta neta media por persona y por hogar frente a provincia, comunidad y total nacional."""
    R, T = cargar_renta_es(), _territorio_ine()
    m = R["munis"][zona]
    cod = m["provincia"]
    tp = T["prov"][cod]
    prov, ca, nac = R["provincias"][cod], R["ccaa"][tp["ccaa"]], R["nacional"]
    grupo = R["por_prov"][cod]
    nombre = __import__("catalogo").nombre_para_slug(m["nombre"])
    nombres = {z: __import__("catalogo").nombre_para_slug(x["nombre"]) for z, x in R["munis"].items()}
    ficha = {"zona": zona, "tipo": "es_renta_municipio", "idioma": "es", "nombre": nombre, "provincia": cod, "nombre_provincia": tp["nombre"],
             "nombre_ccaa": tp["nombre_ccaa"], "periodo": R["periodo"], "anio": R["anio"], "indicadores": {}, "orden_indicadores": []}
    for k in RENTA_ES_CLAVES:
        v = m[k]
        en_prov = {z: x[k] for z, x in grupo.items() if x.get(k) is not None}
        en_pais = {z: x[k] for z, x in R["munis"].items() if x.get(k) is not None}
        orden = sorted(((z, x, nombres[z]) for z, x in en_prov.items()), key=lambda t: (-t[1], t[2]))
        arriba, abajo = _vecinos(orden, zona)
        provs = {c: x[k] for c, x in R["provincias"].items() if x.get(k) is not None}
        t = {"valor": int(v), "valor_provincia": int(prov[k]), "dif_provincia_pct": pct(v, prov[k]),
             "valor_ccaa": int(ca[k]), "dif_ccaa_pct": pct(v, ca[k]), "valor_nacional": int(nac[k]), "dif_nacional_pct": pct(v, nac[k]),
             "puesto_provincia": puesto(en_prov, zona), "puesto_espana": puesto(en_pais, zona), "puesto_de_la_provincia": puesto(provs, cod),
             "mas_alta": {"nombre": orden[0][2], "valor": int(orden[0][1])}, "mas_baja": {"nombre": orden[-1][2], "valor": int(orden[-1][1])},
             "es_la_mas_alta": orden[0][0] == zona, "es_la_mas_baja": orden[-1][0] == zona,
             "arriba": None if arriba is None else {"nombre": arriba["nombre"], "valor": int(arriba["valor"])},
             "abajo": None if abajo is None else {"nombre": abajo["nombre"], "valor": int(abajo["valor"])}}
        ficha["indicadores"][k] = t
        ficha["orden_indicadores"].append(k)
    extra = {k: int(m[k]) for k in RENTA_ES_EXTRA if m.get(k) is not None}
    if extra:
        ficha["otros"] = extra
    if m.get("mediana_uc") is not None and m.get("media_uc") is not None:
        ficha["mediana_vs_media_pct"] = pct(m["mediana_uc"], m["media_uc"])
    ficha["n_municipios_provincia"] = len(grupo)
    ficha["fuente_municipios"] = _fuente_renta_es(R, m["tabla"])
    ficha["fuente_territorios"] = _fuente_renta_es(R, None)
    return ficha


def ficha(tema: dict) -> dict:
    t = tema["tipo"]
    if t == TIPO_FR:
        return ficha_fr(tema["zona"])
    if t == TIPO_RME:
        return ficha_renta_es(tema["zona"])
    return ficha_us_m(tema["zona"], t) if t in METRICAS_US else ficha_us(tema["zona"])


def cifras_citables(f: dict) -> list[float]:
    """Todos los números de la ficha (valores, diferencias, puestos, años) y sus valores absolutos."""
    out: list[float] = []

    def rec(x, clave=""):
        if isinstance(x, dict):
            if clave.startswith("fuente"):
                return
            for k, v in x.items():
                rec(v, k)
        elif isinstance(x, list):
            for v in x:
                rec(v, clave)
        elif isinstance(x, bool) or x is None:
            return
        elif isinstance(x, str):
            if clave.startswith("nombre"):  # «Paris 15e Arrondissement»: el 15 es parte del nombre oficial
                out.extend(float(n) for n in re.findall(r"\d+", x))
        elif isinstance(x, (int, float)):
            out.append(float(x))
            if x < 0:
                out.append(float(-x))
    rec(f)
    for cod in (f.get("departamento"), f.get("zona"), f.get("estado")):
        if cod and str(cod).isdigit():
            out.append(float(int(cod)))
    out.append(float(str(f["periodo"])[:4]))
    if f["tipo"] == "es_renta_municipio":
        out.append(float(f["anio"]))
    if f["tipo"] == "us_condado":
        out.append(float(f["anio_inicio"]))
    return out


# ------------------------------------------------------------------ formato
def eur(x: float, loc: str) -> str:
    return idiomas.numero(x, 0, loc)


def pct_txt(x: float, loc: str) -> str:
    s = idiomas.numero(x, 1, loc)
    return ("+" if x > 0 else "") + s + (" %" if loc == "fr" else "%")


def principal(f: dict) -> tuple[str, dict]:
    """Tipo de inmueble principal de una commune: appartement si hay dato, si no maison."""
    k = f["orden_tipos"][0]
    return k, f["tipos"][k]


# ------------------------------------------------------------------ SEO (h1, <title>, meta description)
def _elige(cands: list[str], lo: int, hi: int, ideal: int) -> str:
    dentro = [c for c in cands if lo <= len(c) <= hi]
    if dentro:
        return min(dentro, key=lambda c: (abs(len(c) - ideal), cands.index(c)))
    return min(cands, key=lambda c: (max(lo - len(c), len(c) - hi), cands.index(c)))


def h1(f: dict, maximo: int = 70) -> str:
    if f["tipo"] == "fr_municipio":
        n, d, y = f["nombre"], f["nombre_departamento"], f["periodo"]
        cands = [f"Prix immobilier au m² à {n} ({d}) — DVF {y}", f"Prix immobilier au m² à {n} ({d})",
                 f"Prix immobilier au m² à {n}", f"Prix au m² à {n}", f"Prix m² {n}"]
    elif f["tipo"] == "es_renta_municipio":
        n, d, y = f["nombre"], f["nombre_provincia"], f["periodo"]
        cands = [f"Renta media de los hogares en {n} ({d}): Atlas INE {y}", f"Renta media de los hogares en {n} ({d})",
                 f"Renta media de los hogares en {n}", f"Renta de los hogares en {n}", f"Renta en {n}"]
    else:
        n, c = f["nombre"], f["nombre_condado"]
        m = metrica(f)
        if m == "rent":
            cands = [f"Median gross rent in {n}", f"Median rent in {n}", f"Rent in {n}", f"Median gross rent in {c}", f"Rent in {c}"]
        elif m == "income":
            cands = [f"Median household income in {n}", f"Household income in {n}", f"Median household income in {c}", f"Income in {c}"]
        else:
            cands = [f"Median home value in {n}", f"Home value in {n}", f"Median home value in {c}", f"Home value in {c}"]
    return next((c for c in cands if len(c) <= maximo), cands[-1][:maximo])


def titulo_seo(f: dict, s: dict) -> str:
    lo, hi = s["min_titulo"], s["max_titulo"]
    if f["tipo"] == "fr_municipio":
        n, d, y = f["nombre"], f["nombre_departamento"], f["periodo"]
        v = eur(principal(f)[1]["valor"], "fr")
        base = [f"Prix immobilier au m² à {n} ({d}) — DVF {y}", f"Prix immobilier au m² à {n} ({d}) : {v} € — DVF {y}",
                f"Prix au m² à {n} ({d}) : {v} € — DVF {y}", f"Prix immobilier {n} ({d}) : {v} €/m² — DVF {y}",
                f"Prix immobilier au m² à {n} ({d}) en {y}", f"Prix immobilier au m² à {n} : {v} € — DVF {y}",
                f"Prix immobilier {n} ({d}) : {v} €/m² en {y}", f"Prix m² {n} ({d}) : {v} € en {y}",
                f"Prix m² à {n} : {v} €/m² — DVF {y}", f"Prix immobilier au m² à {n} — DVF {y}", f"Prix immobilier {n} : {v} €/m²",
                f"Prix au m² {n} : {v} € en {y} — DVF", f"Prix immobilier m² {n} {y} : {v} €", f"Prix m² {n} : {v} €", f"Prix m² {n} ({y}) : {v} €", f"Prix m² {n} {y}"]
        marca = " · Cifra Útil"
    elif f["tipo"] == "es_renta_municipio":
        n, d, y = f["nombre"], f["nombre_provincia"], f["periodo"]
        v = idiomas.numero(f["indicadores"]["neta_persona"]["valor"], 0, "es")
        base = [f"Renta media de los hogares en {n} ({d}): Atlas INE {y}", f"Renta media en {n} ({d}): {v} € por persona ({y})",
                f"Renta media de los hogares en {n} ({d}) en {y}", f"Renta media en {n} ({d}): {v} € por persona",
                f"Renta de los hogares en {n} ({d}): {v} € por persona", f"Renta media en {n}: {v} € por persona (INE {y})",
                f"Renta media de los hogares en {n}: {v} € ({y})", f"Renta media en {n} ({d}) en {y}: {v} € por persona",
                f"Renta media de {n} ({d}): {v} € por persona", f"Renta de los hogares en {n}: {v} € por persona ({y})",
                f"Renta en {n} ({d}): {v} € por persona, INE {y}", f"Renta media en {n}: {v} € por persona", f"Renta en {n}: {v} € por persona ({y})",
                f"Renta media de los hogares en {n} — Atlas INE {y}", f"Renta media de los hogares en {n} en {y}", f"Renta media en {n}: {v} €",
                f"Renta en {n}: {v} € por persona", f"Renta de {n}: {v} € por persona", f"Renta media de {n} en {y}: {v} €", f"Renta en {n} en {y}: {v} €",
                f"Renta media {n} {y}: {v} € por persona", f"Renta {n} {y}: {v} € por persona", f"Renta {n} {y}: {v} €", f"Renta de {n} ({y}): {v} €",
                f"Renta {n}: {v} €", f"{n}: renta {v} €", f"{n}: renta media {v} €", f"{n}: renta {y} {v} €", f"{n}: renta neta {v} €"]
        marca = " · Cifra Útil"
    elif metrica(f) in ("rent", "income"):
        n, c = f["nombre"], f["nombre_condado"]
        v = "$" + idiomas.numero(f["valor"], 0, "en-us")
        y0, y1 = f["anio_inicio"], f["anio_fin"]
        cc = c.replace(" Planning Region", "")
        if metrica(f) == "rent":
            t1, t2, t3 = "Median Gross Rent", "Median Rent", "Rent"
            suf = "per month"
        else:
            t1, t2, t3 = "Median Household Income", "Median Income", "Income"
            suf = "a year"
        base = [f"{t1} in {n}: {v}", f"{t1} in {n} ({y0}-{y1})", f"{t1} in {n}: {v} ({y1})", f"{n} {t1}: {v} ({y0}-{y1})",
                f"{t1} in {n} ({y1})", f"{t1}, {n}: {v}", f"{t1} in {c}: {v} ({y0}-{y1})", f"{t1} in {c}: {v}", f"{n}: {t1} {v}",
                f"{c} {t1}: {v} ({y0}-{y1})", f"{t1} in {n} | ACS {y0}-{y1}", f"{t2} in {n}: {v}", f"{t2} in {n}: {v} {suf}",
                f"{c} {t1}: {v}", f"{t1}, {c}: {v}", f"{t2} in {c}: {v} ({y0}-{y1})", f"{t2}, {c}: {v} ({y1})", f"{c} {t2}: {v}",
                f"{t1} {c} {v}", f"{c}: {t1} ({y1})", f"{c}: {v} {t1}", f"{cc} {t1}: {v}", f"{cc}: {t1} {v}", f"{t3} in {n}: {v}",
                f"{t3} in {c}: {v}", f"{c} {t3}: {v}", f"{cc} {t2}: {v}", f"{t3}, {cc}: {v}", f"{cc} {t3} {v}", f"{n} {t3}: {v}",
                f"{t1} in {cc}: {v}", f"{t2}: {n}, {v}", f"{t3}: {n}, {v}", f"{t3}, {n}: {v}"]
        marca = " | Cifra Útil"
    else:
        n, c = f["nombre"], f["nombre_condado"]
        v = "$" + idiomas.numero(f["valor"], 0, "en-us")
        y0, y1 = f["anio_inicio"], f["anio_fin"]
        base = [f"Median Home Value in {n}: {v}", f"Median Home Value in {n} ({y0}-{y1})", f"Median Home Value in {n}: {v} ({y1})",
                f"{n} Median Home Value: {v} ({y0}-{y1})", f"Median Home Value in {n} ({y1})", f"Median Home Value, {n}: {v}",
                f"Median Home Value in {c}: {v} ({y0}-{y1})", f"Median Home Value in {c}: {v}", f"{n}: Median Home Value {v}",
                f"{c} Median Home Value: {v} ({y0}-{y1})", f"Median Home Value in {n} | ACS {y0}-{y1}",
                f"Home Value in {n}: {v}", f"{c} Median Home Value: {v}", f"Median Home Value, {c}: {v}", f"Home Value, {c}: {v} ({y1})",
                f"{c} Home Value: {v}", f"Median Home Value {c} {v}", f"{c}: Median Home Value ({y1})", f"{c}: {v} Median Value",
                f"{c.replace(' Planning Region', '')} Median Home Value: {v}", f"{c.replace(' Planning Region', '')}: Median Home Value {v}"]
        marca = " | Cifra Útil"
    cands = base + [b + marca for b in base]
    return _elige(cands, lo, hi, (lo + hi) // 2 + 1)


def descripcion_seo(f: dict, s: dict) -> str:
    lo, hi = s["min_descripcion"], s["max_descripcion"]
    if f["tipo"] == "fr_municipio":
        n, d, y = f["nombre"], f["nombre_departamento"], f["periodo"]
        partes = []
        if "appartement" in f["tipos"]:
            partes.append(f"{eur(f['tipos']['appartement']['valor'], 'fr')} €/m² pour un appartement")
        if "maison" in f["tipos"]:
            partes.append(f"{eur(f['tipos']['maison']['valor'], 'fr')} €/m² pour une maison")
        cifras = " et ".join(partes)
        heads = [f"Prix immobilier au m² à {n} ({d}) en {y} : {cifras} (médiane des ventes DVF).",
                 f"Prix immobilier au m² à {n} ({d}) en {y} : {cifras}.",
                 f"Prix au m² à {n} ({d}) en {y} : {cifras}.",
                 f"Prix au m² à {n} en {y} : {cifras}.",
                 f"{n} ({d}) : {cifras} en {y}."]
        tails = ["", " Comparaison avec le département et classement.", " Comparaison avec le département.", " Données DVF de la DGFiP.",
                 " Classement dans le département, source DVF.", " Comparaison avec le département et source DVF.",
                 " Comparaison avec le département, classement et source DVF (DGFiP).", " Comparez avec le département.",
                 " Données officielles DVF, comparaison avec le département."]
    elif f["tipo"] == "es_renta_municipio":
        n, d, y = f["nombre"], f["nombre_provincia"], f["periodo"]
        ip, ih = f["indicadores"]["neta_persona"], f["indicadores"]["neta_hogar"]
        num = lambda x: idiomas.numero(x, 0, "es")  # noqa: E731
        dp = ip["dif_provincia_pct"]
        cmp_ = f"un {idiomas.numero(abs(dp), 1, 'es')} % {'por encima' if dp >= 0 else 'por debajo'} de la media de la provincia"
        heads = [f"Renta media en {n} ({d}) en {y}: {num(ip['valor'])} € netos por persona y {num(ih['valor'])} € por hogar, {cmp_}.",
                 f"Renta media en {n} ({d}) en {y}: {num(ip['valor'])} € netos por persona y {num(ih['valor'])} € por hogar.",
                 f"Renta neta media en {n} ({d}) en {y}: {num(ip['valor'])} € por persona, {cmp_}.",
                 f"Renta neta media en {n} en {y}: {num(ip['valor'])} € por persona y {num(ih['valor'])} € por hogar.",
                 f"{n} ({d}): renta neta media de {num(ip['valor'])} € por persona en {y}."]
        tails = ["", " Comparación con la provincia y España, y puesto.", " Comparación con la provincia, la comunidad y España.",
                 " Datos del Atlas de renta del INE.", " Datos del INE: comparación con la provincia y puesto.",
                 " Atlas de distribución de renta de los hogares (INE), con comparación y ranking.", " Fuente: Atlas de renta de los hogares del INE.",
                 " Compárala con la provincia y con España.", " Con comparación y puesto en la provincia, fuente INE."]
    elif metrica(f) in ("rent", "income"):
        n, c = f["nombre"], f["nombre_condado"]
        v = "$" + idiomas.numero(f["valor"], 0, "en-us")
        y0, y1 = f["anio_inicio"], f["anio_fin"]
        sv = "$" + idiomas.numero(f["valor_estado"], 0, "en-us")
        up = lambda x: "above" if x >= 0 else "below"  # noqa: E731
        dpa = f"{idiomas.numero(abs(f['dif_pais_pct']), 1, 'en-us')}% {up(f['dif_pais_pct'])} the U.S. median"
        dst = f"{idiomas.numero(abs(f['dif_estado_pct']), 1, 'en-us')}% {up(f['dif_estado_pct'])} the state median"
        if metrica(f) == "rent":
            core, core2 = f"Median gross rent in {n}", f"{n}: median gross rent of {v} a month"
        else:
            core, core2 = f"Median household income in {n}", f"{n}: median household income of {v} a year"
        heads = [f"{core}: {v} (ACS {y0}-{y1}), {dst} of {sv} and {dpa}.", f"{core}: {v} (ACS {y0}-{y1}), {dst} and {dpa}.",
                 f"{core}: {v} (ACS {y0}-{y1}), {dst} of {sv}.", f"{core}: {v} (ACS {y0}-{y1}), {dst}.",
                 f"{core}: {v} (ACS {y0}-{y1}).", f"{core2} ({y0}-{y1}).", f"{core.replace(n, c)}: {v} (ACS {y0}-{y1})."]
        tails = ["", " Compare it with the state and see how the county ranks.", " Compared with the state and ranked by county.",
                 " U.S. Census Bureau data, compared with the state.", " Source: U.S. Census Bureau, American Community Survey 5-year table "
                 + ("B25064." if metrica(f) == "rent" else "B19013."), " Ranked within the state; source: U.S. Census Bureau.",
                 " Compared with the state and the U.S.; Census Bureau ACS.", " See the margin of error and the county rank in the state.",
                 " Includes the margin of error and the rank in the state.", " Source: Census Bureau ACS."]
    else:
        n, c = f["nombre"], f["nombre_condado"]
        v = "$" + idiomas.numero(f["valor"], 0, "en-us")
        y0, y1 = f["anio_inicio"], f["anio_fin"]
        sv = "$" + idiomas.numero(f["valor_estado"], 0, "en-us")
        heads = [f"Median home value in {n}: {v} (ACS {y0}-{y1}), {idiomas.numero(abs(f['dif_estado_pct']), 1, 'en-us')}% "
                 f"{'above' if f['dif_estado_pct'] >= 0 else 'below'} the state median of {sv}.",
                 f"Median home value in {n}: {v} (ACS {y0}-{y1}), {idiomas.numero(abs(f['dif_estado_pct']), 1, 'en-us')}% "
                 f"{'above' if f['dif_estado_pct'] >= 0 else 'below'} the state median.",
                 f"Median home value in {n}: {v} (ACS {y0}-{y1}).", f"{n}: median home value of {v} ({y0}-{y1}).",
                 f"Median home value in {c}: {v} (ACS {y0}-{y1})."]
        tails = ["", " Compare it with the state and see how the county ranks.", " Compared with the state and ranked by county.",
                 " U.S. Census Bureau data, compared with the state.", " Source: U.S. Census Bureau, ACS 5-year table B25077.",
                 " Ranked within the state; source: U.S. Census Bureau.", " Compared with the state; U.S. Census Bureau ACS.",
                 " See the margin of error and the county rank in the state.", " Includes the margin of error and the rank in the state.",
                 " Source: Census Bureau ACS."]
    cands = [h + t for h in heads for t in tails]
    return _elige(cands, lo, hi, hi - 5)


# ------------------------------------------------------------------ cuántas entran en cada lote
TANDA_POR_TIPO = 150  # páginas nuevas por tipo y por lote (límite de seguridad: cada una necesita un texto redactado)


def tanda_por_tipo() -> int:
    """Tope de piezas nuevas de cada tipo por lote. Se cambia sin tocar config.json con FABRICA_INTL_TANDA (p. ej. 10 en una prueba)."""
    import os
    try:
        return max(0, int(os.environ.get("FABRICA_INTL_TANDA", TANDA_POR_TIPO)))
    except ValueError:
        return TANDA_POR_TIPO


def candidatos_intl(temas: dict, registro: list[dict], tanda: int | None = None) -> list[dict]:
    """Temas de Francia/EE. UU. que el radar propone en este lote: los de más peso (FR: ventas DVF de la commune; US: precisión
    del dato) que aún no se han producido ni están en curso, hasta completar `tanda` por tipo contando los que ya esperan
    redacción (así no se acumulan encargos sin atender)."""
    from seleccion import ESTADOS_QUE_CUENTAN
    tanda = tanda_por_tipo() if tanda is None else tanda
    ocupados = {r["tema"] for r in registro if r["estado"] in ESTADOS_QUE_CUENTAN}
    en_curso = {r["tema"] for r in registro if r["estado"] in ("en_proceso", "esperando_redaccion")}
    out = []
    for tipo in TIPOS:
        todos = [t for t in temas.values() if t.get("tipo") == tipo]
        hueco = tanda - sum(1 for t in todos if t["id"] in en_curso)
        libres = sorted((t for t in todos if t["id"] not in ocupados), key=lambda t: (-t["peso"], t["id"]))
        out += libres[:max(0, hueco)]
    return out
