"""Vivienda de otros países para la fábrica: Francia (DVF 2025 por commune) y EE. UU. (Census ACS por condado).

Solo lee data/intl_*.json (ya descargados y validados) y calcula con ellos; no inventa ninguna cifra.
  - Francia (idioma «fr»): «Prix immobilier au m² à <commune> (<département>) — DVF 2025». Una página por commune con
    mediana de precio/m² de appartement y/o maison (el dato solo existe con ≥ 20 ventas por tipo).
  - EE. UU. (idioma «en-us»): «Median home value in <County>, <State>». Una página por condado con valor mediano
    declarado (ACS 5 años, tabla B25077); los 5 condados sin estimación no tienen página.
Aquí viven: el catálogo de temas, la ficha de datos de cada página, sus cifras citables, el SEO (h1, <title>,
meta description) y los índices por département / estado.
Categoría de los temas: «vivienda» (como las españolas), con tipo «vivienda_fr_municipio» o «vivienda_us_condado»,
para que cuenten en el panel y en el despacho igual que el resto.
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
TIPOS = (TIPO_FR, TIPO_US)
LOC_DE_TIPO = {TIPO_FR: "fr", TIPO_US: "en-us"}
TIPOS_FR = ("appartement", "maison")
# Dominios de las fuentes oficiales de estos dos países (data.gouv.fr/Etalab-DGFiP y Census Bureau). Los usa el robot (estación 6)
# solo para las páginas de estos tipos; no sustituyen a «robot.dominios_oficiales» de config.json (que sigue mandando en España).
DOMINIOS_OFICIALES_INTL = {"files.data.gouv.fr", "www.data.gouv.fr", "data.gouv.fr", "www2.census.gov", "www.census.gov", "census.gov"}


def es_intl(tema: dict) -> bool:
    return (tema or {}).get("tipo") in TIPOS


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


# ------------------------------------------------------------------ catálogo
def titulo_fr(nombre: str, dep: str, anio: str = "2025") -> str:
    return f"Prix immobilier au m² à {nombre} ({dep}) — DVF {anio}"


def titulo_us(nombre: str) -> str:
    return f"Median home value in {nombre}"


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
    return out


def temas_intl() -> dict:
    """Temas del catálogo de ambos países (copias: quien los reciba puede modificarlos)."""
    return {k: dict(v) for k, v in _catalogo_intl().items()}


def slug_indice_depto(codigo: str, nombre: str) -> str:
    return f"departement-{slug(nombre)}-{codigo.lower()}"


def slug_indice_estado(nombre: str) -> str:
    return f"state-{slug(nombre)}"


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


def ficha(tema: dict) -> dict:
    return ficha_fr(tema["zona"]) if tema["tipo"] == TIPO_FR else ficha_us(tema["zona"])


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
    else:
        n, c = f["nombre"], f["nombre_condado"]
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
