#!/usr/bin/env python3
"""Convierte los ficheros oficiales de data/raw/ en data/*.json con metadatos por cifra.

Salidas:
  data/territorio.json                       zonas (INE), municipios >25.000 hab. con población oficial
  data/vivienda_valor_tasado.json            valor tasado €/m² por CCAA/provincia (total, <=5 años, >5 años)
  data/vivienda_valor_tasado_municipios.json valor tasado €/m² en municipios >25.000 hab.
  data/vivienda_suelo.json                   precio suelo urbano €/m² (total y por tamaño de municipio) + nº transacciones
  data/informes/cruce_municipios.json        diagnóstico del cruce de nombres con el INE

Reglas: no se corrige ni se imputa ninguna cifra. Las celdas 'n.r', 'n.s.', '.' se guardan como
valor null con el código original. Si una etiqueta territorial no se reconoce, el script FALLA.
"""
from __future__ import annotations

import datetime as dt
import html
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import openpyxl  # noqa: E402
import xlrd  # noqa: E402

from comun import (  # noqa: E402
    CODIGOS_NO_DATO,
    DATA,
    RAW,
    cargar_json,
    fuente,
    guardar_json,
    meta_fuente,
    normaliza_nombre,
    periodo,
    sin_acentos,
    variantes_nombre,
)

AHORA = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

# --------------------------------------------------------------------------------------------
# Territorio (INE)
# --------------------------------------------------------------------------------------------
UNIPROVINCIALES = {"03": "33", "04": "07", "06": "39", "13": "28", "14": "30", "15": "31", "17": "26"}


def clave(s: str) -> str:
    s = sin_acentos(str(s)).lower()
    s = re.sub(r"[^a-z0-9]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def leer_codigos_ine():
    t = (RAW / fuente("ine_codigos")["fichero"]).read_text(encoding="utf-8", errors="replace")
    ccaa, provs = {}, {}
    for fila in re.findall(r"<tr.*?</tr>", t, re.S):
        c = [re.sub(r"\s+", " ", html.unescape(re.sub("<[^>]+>", "", x))).strip()
             for x in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", fila, re.S)]
        if len(c) == 4 and re.fullmatch(r"\d\d", c[0]) and re.fullmatch(r"\d\d", c[2]):
            ccaa[c[0]] = c[1]
            provs[c[2]] = {"nombre": c[3], "ccaa": c[0]}
        elif len(c) >= 2 and re.fullmatch(r"\d\d", c[0]) and c[0] in ("18", "19"):
            pass
    # Ceuta y Melilla aparecen en la tabla como "Ciudades Autónomas"
    for fila in re.findall(r"<tr.*?</tr>", t, re.S):
        c = [re.sub(r"\s+", " ", html.unescape(re.sub("<[^>]+>", "", x))).strip()
             for x in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", fila, re.S)]
        if len(c) == 4 and c[0] in ("18", "19"):
            ccaa[c[0]] = c[1]
            provs[c[2]] = {"nombre": c[3], "ccaa": c[0]}
    if len(provs) != 52 or len(ccaa) != 19:
        raise SystemExit(f"Códigos INE incompletos: {len(ccaa)} CCAA, {len(provs)} provincias")
    return ccaa, provs


def nombre_legible_ine(n: str) -> str:
    """'Balears, Illes' -> 'Illes Balears'; 'Madrid, Comunidad de' -> 'Comunidad de Madrid'."""
    m = re.match(r"^(.*?),\s*(.+)$", n)
    return f"{m.group(2)} {m.group(1)}" if m else n


def construir_zonas(ccaa, provs):
    zonas = {"ES": {"id": "ES", "tipo": "nacional", "nombre": "España (total nacional)"}}
    for c, n in ccaa.items():
        hijas = sorted(p for p, v in provs.items() if v["ccaa"] == c)
        zonas[f"CA{c}"] = {"id": f"CA{c}", "tipo": "ccaa", "nombre": nombre_legible_ine(n),
                           "codigo_ine": c, "provincias": hijas}
    for p, v in provs.items():
        z = {"id": f"P{p}", "tipo": "provincia", "nombre": nombre_legible_ine(v["nombre"]),
             "codigo_ine": p, "ccaa": f"CA{v['ccaa']}"}
        if len(zonas[f"CA{v['ccaa']}"]["provincias"]) == 1:
            # Provincia = comunidad: la fuente solo publica la fila de la comunidad (mismo territorio).
            z["equivale_a"] = f"CA{v['ccaa']}"
        zonas[z["id"]] = z
    zonas["CEML"] = {"id": "CEML", "tipo": "agregado_fuente", "nombre": "Ceuta y Melilla (agregado)",
                     "provincias": ["51", "52"]}
    return zonas


def etiquetas_zona(provs):
    """Etiqueta de las tablas del Ministerio -> id de zona. Lista cerrada: lo desconocido falla."""
    m = {
        "total nacional": "ES",
        "andalucia": "CA01", "aragon": "CA02", "asturias principado de": "CA03",
        "balears illes": "CA04", "baleares": "CA04", "canarias": "CA05", "cantabria": "CA06",
        "castilla y leon": "CA07", "castilla la mancha": "CA08", "cataluna": "CA09",
        "comunidad valenciana": "CA10", "comunitat valenciana": "CA10", "extremadura": "CA11",
        "galicia": "CA12", "madrid comunidad de": "CA13", "murcia region de": "CA14",
        "navarra comunidad foral de": "CA15", "navarra com foral de": "CA15", "pais vasco": "CA16", "rioja la": "CA17",
        "ceuta": "CA18", "melilla": "CA19", "ceuta y melilla": "CEML",
        # variantes de provincias que usa el Ministerio
        "palmas las": "P35", "coruna a": "P15", "alava": "P01", "araba alava": "P01",
        "guipuzcoa": "P20", "vizcaya": "P48", "avila": "P05",
        "alicante": "P03", "castellon": "P12", "valencia": "P46",
    }
    for p, v in provs.items():
        if p in ("51", "52"):
            continue
        k = clave(v["nombre"])
        if p in UNIPROVINCIALES.values():
            continue  # en las tablas provinciales aparecen como fila de comunidad
        m.setdefault(k, f"P{p}")
        m.setdefault(clave(nombre_legible_ine(v["nombre"])), f"P{p}")
    return m


def etiquetas_provincia_municipal(provs):
    """En la tabla municipal la columna 'Provincia' usa nombres de provincia (también uniprovinciales)."""
    m = {}
    for p, v in provs.items():
        m[clave(v["nombre"])] = p
        m[clave(nombre_legible_ine(v["nombre"]))] = p
        for parte in v["nombre"].split("/"):
            m[clave(parte)] = p
    m.update({"palmas las": "35", "coruna a": "15", "alava": "01", "araba alava": "01", "guipuzcoa": "20",
              "vizcaya": "48", "baleares": "07", "balears illes": "07", "illes balears": "07",
              "la rioja": "26", "rioja la": "26", "las palmas": "35", "a coruna": "15", "avila": "05",
              "santa cruz tenerife": "38", "s c tenerife": "38", "sta cruz de tenerife": "38",
              # erratas y cortes de línea presentes en la propia tabla del Ministerio (solo orientan el cruce INE)
              "cordaba": "14", "valladodid": "47", "la coruna": "15", "santa cruz de": "38", "tenerife": "38"})
    return m


def leer_municipios_ine():
    wb = openpyxl.load_workbook(RAW / fuente("ine_municipios")["fichero"], read_only=True)
    ws = wb.active
    out = []
    for fila in ws.iter_rows(min_row=3, values_only=True):
        if not fila or not fila[1] or not fila[2]:
            continue
        out.append({"cpro": str(fila[1]).zfill(2), "cmun": str(fila[2]).zfill(3), "nombre": str(fila[4]).strip()})
    if len(out) < 8000:
        raise SystemExit(f"Diccionario INE sospechoso: {len(out)} municipios")
    return out


def leer_padron():
    d = cargar_json(RAW / fuente("ine_padron")["fichero"])
    pob, fechas = {}, set()
    for s in d:
        md = {x["T3_Variable"]: x for x in s["MetaData"]}
        if md.get("Sexo", {}).get("Nombre") != "Total":
            continue
        cod = md["Municipios"]["Codigo"]
        if not re.fullmatch(r"\d{5}", cod or ""):
            continue
        if not s["Data"] or s["Data"][0].get("Valor") is None:
            continue  # municipio sin cifra en el último periodo (p. ej. extinguido)
        dato = s["Data"][0]
        pob[cod] = int(dato["Valor"])
        fechas.add(dato["Fecha"][:10])
    if len(fechas) != 1:
        raise SystemExit(f"El padrón trae varias fechas: {fechas}")
    return pob, fechas.pop()


def tramo_poblacion(n: int) -> str:
    """Tramos de la Estadística de Precios de Suelo (metodología, apartado 4.1 / 7)."""
    if n < 1000:
        return "t1"
    if n <= 5000:
        return "t2"
    if n <= 10000:
        return "t3"
    if n <= 50000:
        return "t4"
    return "t5"


# --------------------------------------------------------------------------------------------
# Tablas trimestrales provinciales (formato común del Boletín Estadístico)
# --------------------------------------------------------------------------------------------
RX_ANYO = re.compile(r"A[ñn]o\s+(\d{4})")
RX_TRIM = re.compile(r"^\s*([1-4])\s*º")


def celda_valor(v):
    if isinstance(v, (int, float)):
        return round(float(v), 2), None
    s = str(v).strip()
    if s.lower() in CODIGOS_NO_DATO:
        return None, (s or "vacío")
    try:
        return round(float(s.replace(",", ".")), 2), None
    except ValueError:
        raise ValueError(f"Celda no numérica desconocida: {v!r}")


def parsear_hoja_trimestral(sh, etiquetas, fichero):
    fila_anyo = next((r for r in range(min(sh.nrows, 30))
                      if any(RX_ANYO.search(str(x)) for x in sh.row_values(r))), None)
    if fila_anyo is None:
        raise ValueError(f"{fichero}/{sh.name}: sin cabecera de años")
    fila_trim = next(r for r in range(fila_anyo + 1, fila_anyo + 4)
                     if sum(1 for x in sh.row_values(r) if RX_TRIM.match(str(x))) >= 1)
    columnas, anyo, var_cols = {}, None, {}
    for c in range(sh.ncols):
        a = RX_ANYO.search(str(sh.cell_value(fila_anyo, c)))
        if a:
            anyo = int(a.group(1))
        tq = RX_TRIM.match(str(sh.cell_value(fila_trim, c)))
        if tq and anyo:
            columnas[c] = periodo(anyo, int(tq.group(1)))
        cab = " ".join(str(sh.cell_value(r, c)) for r in range(fila_anyo, fila_trim + 1)).lower()
        if "variaci" in cab or "trimestral" in cab or "anual" in cab:
            if "trimestral" in cab:
                var_cols["trimestral"] = c
            elif "anual" in cab:
                var_cols["anual"] = c
    # Cabeceras "Variación" partidas en dos filas: se recorre la fila de trimestres
    for c in range(sh.ncols):
        t = str(sh.cell_value(fila_trim, c)).strip().lower()
        if t == "trimestral":
            var_cols["trimestral"] = c
        elif t in ("anual", "interanual"):
            var_cols["anual"] = c
    v_cab = [c for c in range(sh.ncols) if "variaci" in str(sh.cell_value(fila_anyo, c)).lower()]
    if v_cab and not var_cols:
        textos = [str(sh.cell_value(fila_anyo, c)).lower() for c in v_cab]
        for c, t in zip(v_cab, textos):
            var_cols["anual" if ("anual" in t or "interanual" in t) else "trimestral"] = c
    filas = {}
    empezado = False
    for r in range(fila_trim + 1, sh.nrows):
        etiqueta = str(sh.cell_value(r, 1)).strip()
        if not etiqueta:
            if empezado:
                break
            continue
        if etiqueta.lower().startswith(("n.r", "n.s", "fuente", "(*)", "nota")):
            break
        empezado = True
        k = clave(etiqueta)
        if k not in etiquetas:
            raise ValueError(f"{fichero}/{sh.name} fila {r}: etiqueta territorial desconocida {etiqueta!r}")
        obs = {}
        for c, per in columnas.items():
            val, cod = celda_valor(sh.cell_value(r, c))
            obs[per] = (val, cod)
        var = {}
        for tipo, c in var_cols.items():
            val, _ = celda_valor(sh.cell_value(r, c))
            if val is not None:
                var[tipo] = val
        filas[etiquetas[k]] = {"etiqueta": etiqueta, "obs": obs, "var": var}
    return filas, max(columnas.values(), key=lambda p: (int(p[:4]), int(p[-1])))


def parsear_libro_trimestral(fid, etiquetas):
    f = fuente(fid)
    libro = xlrd.open_workbook(RAW / f["fichero"])
    series = {}
    ultimo_periodo_libro = None
    conflictos = []
    for sh in libro.sheets():
        filas, ultimo = parsear_hoja_trimestral(sh, etiquetas, f["fichero"])
        for zona, d in filas.items():
            s = series.setdefault(zona, {"etiqueta": d["etiqueta"], "obs": {}, "var": {}, "var_periodo": None})
            for per, vc in d["obs"].items():
                if per in s["obs"] and s["obs"][per] != vc and vc[0] is not None and s["obs"][per][0] is not None:
                    conflictos.append((zona, per, s["obs"][per], vc))
                if per not in s["obs"] or s["obs"][per][0] is None:
                    s["obs"][per] = vc
            if d["var"] and (s["var_periodo"] is None or orden(ultimo) > orden(s["var_periodo"])):
                s["var"], s["var_periodo"] = d["var"], ultimo
        if ultimo_periodo_libro is None or orden(ultimo) > orden(ultimo_periodo_libro):
            ultimo_periodo_libro = ultimo
    if conflictos:
        raise SystemExit(f"{fid}: valores distintos para el mismo periodo en hojas distintas: {conflictos[:5]}")
    return series, ultimo_periodo_libro


def orden(p: str):
    return (int(p[:4]), int(p[-1]))


def a_tabla(fid, series, extra=None):
    out = []
    for zona in sorted(series, key=lambda z: (z != "ES", z)):
        s = series[zona]
        obs = []
        for per in sorted(s["obs"], key=orden):
            val, cod = s["obs"][per]
            o = {"periodo": per, "valor": val}
            if cod:
                o["codigo_fuente"] = cod
            obs.append(o)
        # quita los huecos iniciales anteriores a la primera cifra publicada
        while obs and obs[0]["valor"] is None:
            obs.pop(0)
        item = {"zona": zona, "etiqueta_fuente": s["etiqueta"], "observaciones": obs}
        if s.get("var"):
            item["variacion_publicada"] = {"periodo": s["var_periodo"], **s["var"],
                                           "nota": "Variaciones en % publicadas por la fuente"}
        out.append(item)
    t = {"fuente": meta_fuente(fid), "series": out}
    if extra:
        t.update(extra)
    return t


# --------------------------------------------------------------------------------------------
# Tabla municipal de valor tasado (>25.000 hab.)
# --------------------------------------------------------------------------------------------
TRIM_TXT = {"primer": 1, "segundo": 2, "tercer": 3, "cuarto": 4}


def periodo_hoja_municipal(sh):
    for r in range(min(sh.nrows, 20)):
        t = sin_acentos(str(sh.cell_value(r, 1))).lower()
        m = re.search(r"(primer|segundo|tercer|cuarto)\s+trimestre\s+(?:de|del)?\s*(\d{4})", t)
        if m:
            return periodo(int(m.group(2)), TRIM_TXT[m.group(1)])
    raise ValueError(f"Hoja {sh.name}: no encuentro el trimestre")


def columnas_municipal(sh):
    for r in range(min(sh.nrows, 25)):
        fila = [str(x).strip() for x in sh.row_values(r)]
        if "Municipio" in fila:
            if "Valor medio" in fila and "Tasaciones" in fila:
                return r + 1, fila.index("Valor medio"), fila.index("Tasaciones")
            sub = [str(x).strip() for x in sh.row_values(r + 1)]
            totales = [i for i, x in enumerate(sub) if x == "Total"]
            if len(totales) == 2:
                return r + 2, totales[0], totales[1]
    raise ValueError(f"Hoja {sh.name}: cabecera municipal no reconocida")


def parsear_municipal(prov_alias, ine_munis, padron):
    f = fuente("mivau_vt_4")
    libro = xlrd.open_workbook(RAW / f["fichero"])
    indice = defaultdict(list)
    for m in ine_munis:
        for v in variantes_nombre(m["nombre"]):
            indice[v].append(m)
            sin_art = re.sub(r"^(el|la|los|las|l|es|sa|a|o|os|as|els|les) ", "", v)
            if sin_art != v:
                indice[sin_art].append(m)
    alias = {}
    for a in cargar_json(DATA / "alias_municipios.json")["alias"]:
        destino = [m for m in ine_munis if m["cpro"] == a["provincia"] and m["nombre"] == a["nombre_ine"]]
        if len(destino) != 1:
            raise SystemExit(f"Alias sin destino único en el diccionario INE: {a}")
        alias[normaliza_nombre(a["etiqueta_fuente"])] = destino[0]
    series = {}
    informe = {"reasignados": [], "sin_cruce": [], "ambiguos": [], "por_alias": []}
    for sh in libro.sheets():
        per = periodo_hoja_municipal(sh)
        r0, c_val, c_num = columnas_municipal(sh)
        prov_actual = None
        for r in range(r0, sh.nrows):
            p_lab = str(sh.cell_value(r, 1)).strip()
            m_lab = str(sh.cell_value(r, 2)).strip()
            if p_lab.lower().startswith(("n.r", "n.s", "fuente", "(*)")):
                break
            if p_lab:
                k = clave(p_lab)
                if k not in prov_alias:
                    raise ValueError(f"{sh.name} fila {r}: provincia desconocida {p_lab!r}")
                prov_actual = prov_alias[k]
            if not m_lab:
                continue
            val, cod = celda_valor(sh.cell_value(r, c_val))
            num, _ = celda_valor(sh.cell_value(r, c_num))
            claves = variantes_nombre(m_lab)
            claves |= {re.sub(r"^(el|la|los|las|l|es|sa|a|o|os|as|els|les) ", "", x) for x in claves}
            cands = {(x["cpro"], x["cmun"]): x for k2 in claves for x in indice.get(k2, [])}
            en_prov = [x for x in cands.values() if x["cpro"] == prov_actual]
            grandes = [x for x in cands.values() if padron.get(x["cpro"] + x["cmun"], 0) >= 20000]
            elegido = None
            if normaliza_nombre(m_lab) in alias:
                elegido = alias[normaliza_nombre(m_lab)]
                informe["por_alias"].append({"periodo": per, "etiqueta": m_lab})
            elif len(en_prov) == 1:
                elegido = en_prov[0]
            elif len(grandes) == 1:
                elegido = grandes[0]
                if elegido["cpro"] != prov_actual:
                    informe["reasignados"].append({"periodo": per, "etiqueta": m_lab, "provincia_en_tabla": prov_actual,
                                                   "provincia_ine": elegido["cpro"], "codigo_ine": elegido["cpro"] + elegido["cmun"]})
            elif len(en_prov) > 1 or len(grandes) > 1:
                informe["ambiguos"].append({"periodo": per, "etiqueta": m_lab, "provincia": prov_actual,
                                            "candidatos": [x["cpro"] + x["cmun"] for x in cands.values()]})
                continue
            else:
                informe["sin_cruce"].append({"periodo": per, "etiqueta": m_lab, "provincia": prov_actual})
                continue
            codigo = elegido["cpro"] + elegido["cmun"]
            s = series.setdefault(codigo, {"obs": {}, "etiquetas": set()})
            s["etiquetas"].add(m_lab)
            if per in s["obs"]:
                raise SystemExit(f"Municipio {codigo} duplicado en {per} ({m_lab})")
            o = {"periodo": per, "valor": val}
            if cod:
                o["codigo_fuente"] = cod
            if num is not None:
                o["tasaciones"] = int(num)
            s["obs"][per] = o
    return series, informe


# --------------------------------------------------------------------------------------------
def main() -> int:
    ccaa, provs = leer_codigos_ine()
    zonas = construir_zonas(ccaa, provs)
    etiquetas = etiquetas_zona(provs)
    ine_munis = leer_municipios_ine()
    padron, fecha_padron = leer_padron()
    nombres_ine = {m["cpro"] + m["cmun"]: m["nombre"] for m in ine_munis}

    # Valor tasado provincial
    vt_tablas = {}
    ultimo_vt = None
    for clave_t, fid in (("total", "mivau_vt_1"), ("hasta5", "mivau_vt_1_1"), ("mas5", "mivau_vt_1_2")):
        series, ultimo = parsear_libro_trimestral(fid, etiquetas)
        vt_tablas[clave_t] = a_tabla(fid, series, {"antiguedad": clave_t})
        ultimo_vt = ultimo if clave_t == "total" else ultimo_vt
    guardar_json(DATA / "vivienda_valor_tasado.json", {
        "dataset": "vivienda_valor_tasado",
        "descripcion": "Valor tasado medio de vivienda libre (€/m² de superficie construida) por total nacional, CCAA y provincias. Trimestral.",
        "generado": AHORA,
        "ultimo_periodo": ultimo_vt,
        "notas": ["Las provincias de comunidades uniprovinciales se publican en la fila de la comunidad.",
                  "valor null = la fuente no publica cifra (codigo_fuente: 'n.r' = no representativo o sin observaciones)."],
        "tablas": vt_tablas,
    })

    # Suelo
    suelo = {}
    ultimo_suelo = None
    for clave_t, fid in (("total", "mivau_suelo_4"), ("t1", "mivau_suelo_4_1"), ("t2", "mivau_suelo_4_2"),
                         ("t3", "mivau_suelo_4_3"), ("t4", "mivau_suelo_4_4"), ("t5", "mivau_suelo_4_5")):
        series, ultimo = parsear_libro_trimestral(fid, etiquetas)
        suelo[clave_t] = a_tabla(fid, series, {"tramo": clave_t})
        ultimo_suelo = ultimo if clave_t == "total" else ultimo_suelo
    series, _ = parsear_libro_trimestral("mivau_suelo_1", etiquetas)
    suelo["transacciones"] = a_tabla("mivau_suelo_1", series)
    guardar_json(DATA / "vivienda_suelo.json", {
        "dataset": "vivienda_suelo",
        "descripcion": "Precio medio del m² de suelo urbano (compraventas de terreno sin edificar) y número de transacciones. Trimestral.",
        "generado": AHORA,
        "ultimo_periodo": ultimo_suelo,
        "tramos": {"t1": "Municipios de menos de 1.000 habitantes", "t2": "De 1.000 a 5.000 habitantes",
                   "t3": "De 5.001 a 10.000 habitantes", "t4": "De 10.001 a 50.000 habitantes",
                   "t5": "Más de 50.000 habitantes"},
        "notas": ["valor null = la fuente no publica cifra ('n.s.' o '.'; la metodología no define estos signos).",
                  "Precio = suma de valores / suma de superficies por estrato de superficie, ponderado por nº de transacciones (metodología, ap. 7)."],
        "tablas": suelo,
    })

    # Municipios >25.000
    prov_alias = etiquetas_provincia_municipal(provs)
    series_m, informe = parsear_municipal(prov_alias, ine_munis, padron)
    munis = []
    for cod in sorted(series_m):
        s = series_m[cod]
        obs = [s["obs"][p] for p in sorted(s["obs"], key=orden)]
        munis.append({"municipio": cod, "nombre_ine": nombres_ine[cod], "provincia": cod[:2],
                      "etiquetas_fuente": sorted(s["etiquetas"]), "observaciones": obs})
    guardar_json(DATA / "vivienda_valor_tasado_municipios.json", {
        "dataset": "vivienda_valor_tasado_municipios",
        "descripcion": "Valor tasado medio de vivienda libre (€/m² construido) en municipios de más de 25.000 habitantes. Trimestral. 'tasaciones' = número de tasaciones publicado.",
        "generado": AHORA,
        "notas": ["Municipio identificado con su código INE cruzando el nombre publicado con el diccionario INE 2026 (ver data/informes/cruce_municipios.json)."],
        "tablas": {"total": {"fuente": meta_fuente("mivau_vt_4"), "series": munis}},
    }, compacto=True)
    guardar_json(DATA / "informes" / "cruce_municipios.json", {
        "generado": AHORA,
        "resumen": {k: len(v) for k, v in informe.items()},
        "reasignados_unicos": sorted({(x["etiqueta"], x["provincia_en_tabla"], x["provincia_ine"]) for x in informe["reasignados"]}),
        "sin_cruce_unicos": sorted({(x["etiqueta"], x["provincia"]) for x in informe["sin_cruce"]}),
        "por_alias_unicos": sorted({x["etiqueta"] for x in informe["por_alias"]}),
        "ambiguos_unicos": sorted({(x["etiqueta"], x["provincia"]) for x in informe["ambiguos"]}),
    })

    # Territorio: municipios con dato municipal + población oficial
    lista_munis = []
    for m in munis:
        cod = m["municipio"]
        if cod not in padron:
            continue
        lista_munis.append({"codigo": cod, "nombre": m["nombre_ine"], "provincia": f"P{cod[:2]}",
                            "poblacion": {"periodo": fecha_padron, "valor": padron[cod]},
                            "tramo_suelo": tramo_poblacion(padron[cod])})
    guardar_json(DATA / "territorio.json", {
        "dataset": "territorio",
        "descripcion": "Zonas (códigos INE) y municipios con valor tasado publicado, con su población oficial y tramo de tamaño para la Estadística de Suelo.",
        "generado": AHORA,
        "zonas": list(zonas.values()),
        "notas": ["Tramo de suelo asignado con la población oficial a " + fecha_padron + ". El Ministerio no indica qué año de padrón usa para los tramos: en municipios cercanos a un límite (1.000, 5.000, 10.000, 50.000) el tramo podría diferir."],
        "tablas": {"poblacion": {"fuente": meta_fuente("ine_padron"), "municipios": lista_munis}},
    })
    print(f"Valor tasado: último periodo {ultimo_vt}; suelo: {ultimo_suelo}; municipios con dato: {len(munis)}")
    print("Cruce municipios:", {k: len(v) for k, v in informe.items()})
    return 0


if __name__ == "__main__":
    sys.exit(main())
