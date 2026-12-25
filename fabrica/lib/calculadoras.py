"""Calculadoras de la fábrica: registro de fórmulas (fabrica/formulas_calculadoras.json), módulos de referencia en
Python (fabrica/formulas/<modulo>.py), la MISMA lógica en JavaScript (fabrica/calculadoras/<id>/puro.js) y las
comprobaciones que usa el control de calidad (estación 6).

Una calculadora solo puede producirse si su fórmula está registrada con fuente y URL y sus ≥5 casos de prueba dan el
esperado (tolerancia 0,01) tanto en el módulo Python como en el JavaScript de la página generada.
Las fórmulas de pensiones e impuestos NO viven aquí (van en formulas_verificadas.json, con verificación BOE/AEAT).
"""
from __future__ import annotations

import datetime as dt
import importlib.util
import json
import re
import subprocess
from urllib.parse import urlparse

from fabrica_comun import FABRICA, RAIZ, leer_json, numeros_en_texto

TOLERANCIA = 0.01
MIN_CASOS = 5
CAMPOS = ("id", "descripcion", "fuente", "url_fuente", "tipo_fuente", "formula", "verificado_el", "modulo", "casos_prueba")
TIPOS_FUENTE = ("oficial", "publicacion_cientifica")
RUTA_REGISTRO = FABRICA / "formulas_calculadoras.json"


def registro() -> dict:
    return leer_json(RUTA_REGISTRO, {"formulas": []})


def formula(fid: str, reg: dict | None = None) -> dict | None:
    return next((f for f in (reg or registro())["formulas"] if f.get("id") == fid), None)


def base_de(fid: str) -> str:
    """Las variantes por país/idioma se registran como «<calculadora>__<idioma>» y comparten carpeta y módulo."""
    return fid.split("__")[0]


def dir_calculadora(fid: str):
    return FABRICA / "calculadoras" / base_de(fid)


def cargar_modulo(f: dict):
    ruta = FABRICA / "formulas" / f"{f['modulo']}.py"
    spec = importlib.util.spec_from_file_location("formula_" + f["modulo"], ruta)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# ------------------------------------------------------------------ registro
def validar_registro(f: dict | None, fid: str, reg: dict | None = None) -> list[str]:
    """Fallos de la ficha de la fórmula en el registro (fuente, URL, tipo, casos de prueba...)."""
    if not f:
        return [f"la fórmula «{fid}» no está registrada en formulas_calculadoras.json"]
    reg = reg or registro()
    fallos = [f"fórmula «{fid}»: falta «{c}»" for c in CAMPOS if not f.get(c)]
    if f.get("tipo_fuente") and f["tipo_fuente"] not in TIPOS_FUENTE:
        fallos.append(f"fórmula «{fid}»: tipo_fuente debe ser «oficial» o «publicacion_cientifica»")
    u = f.get("url_fuente")
    if u:
        p = urlparse(u)
        permitidos = set(reg.get("dominios_oficiales", [])) if f.get("tipo_fuente") == "oficial" else \
            set(reg.get("dominios_publicacion_cientifica", []))
        if p.scheme != "https" or p.hostname not in permitidos:
            fallos.append(f"fórmula «{fid}»: la URL de la fuente ({p.hostname}) no está entre los dominios permitidos "
                          f"para una fuente «{f.get('tipo_fuente')}»")
    if f.get("verificado_el"):
        try:
            dt.date.fromisoformat(f["verificado_el"])
        except ValueError:
            fallos.append(f"fórmula «{fid}»: «verificado_el» no es una fecha AAAA-MM-DD")
    casos = f.get("casos_prueba") or []
    if f.get("casos_prueba") is not None and len(casos) < MIN_CASOS:
        fallos.append(f"fórmula «{fid}»: solo {len(casos)} casos de prueba (mínimo {MIN_CASOS})")
    for n, c in enumerate(casos, 1):
        if not isinstance(c.get("entrada"), dict) or not isinstance(c.get("esperado"), (int, float)) or not c.get("origen"):
            fallos.append(f"fórmula «{fid}»: el caso {n} necesita «entrada», «esperado» numérico y «origen»")
    if "__" in fid:
        for c in ("idioma", "pais"):
            if not f.get(c):
                fallos.append(f"fórmula «{fid}»: una variante por país necesita «{c}»")
    if f.get("modulo") and not (FABRICA / "formulas" / f"{f['modulo']}.py").exists():
        fallos.append(f"fórmula «{fid}»: no existe fabrica/formulas/{f['modulo']}.py")
    if not (dir_calculadora(fid) / "puro.js").exists():
        fallos.append(f"fórmula «{fid}»: falta fabrica/calculadoras/{base_de(fid)}/puro.js")
    return fallos


# ------------------------------------------------------------------ comparación de resultados
def _cerca(a, b, tol=TOLERANCIA) -> bool:
    if isinstance(a, bool) or isinstance(b, bool) or isinstance(a, str) or isinstance(b, str):
        return a == b
    if a is None or b is None:
        return a is b
    if isinstance(a, (list, tuple)) or isinstance(b, (list, tuple)):  # resultados en lista (pasos, soluciones…)
        return isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)) and len(a) == len(b) and all(
            _cerca(x, y, tol) for x, y in zip(a, b))
    return abs(a - b) <= tol


def comparar_con_esperado(obtenido: dict, caso: dict, main, etiqueta: str) -> list[str]:
    fallos = []
    if main is None or not _cerca(main, caso["esperado"]):
        fallos.append(f"{etiqueta}: caso {caso['entrada']} da {main}, se esperaba {caso['esperado']}")
    for k, v in (caso.get("esperado_detalle") or {}).items():
        if k not in obtenido or not _cerca(obtenido[k], v):
            fallos.append(f"{etiqueta}: caso {caso['entrada']}, «{k}» da {obtenido.get(k)}, se esperaba {v}")
    return fallos


def _iguales(a, b, ruta="") -> str | None:
    """Compara recursivamente dos resultados (módulo Python frente a JavaScript): números a 1e-6 relativo."""
    if isinstance(a, dict) and isinstance(b, dict):
        for k in a:
            if k not in b:
                return f"{ruta}.{k} no existe en JavaScript"
            r = _iguales(a[k], b[k], f"{ruta}.{k}")
            if r:
                return r
        return None
    if isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):
            return f"{ruta}: longitud {len(a)} frente a {len(b)}"
        for i, (x, y) in enumerate(zip(a, b)):
            r = _iguales(x, y, f"{ruta}[{i}]")
            if r:
                return r
        return None
    if isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool):
        return None if abs(a - b) <= 1e-6 * max(1.0, abs(a)) else f"{ruta}: Python {a} frente a JavaScript {b}"
    return None if a == b else f"{ruta}: Python {a!r} frente a JavaScript {b!r}"


def probar_python(f: dict) -> list[str]:
    fallos = []
    try:
        mod = cargar_modulo(f)
    except Exception as e:  # noqa: BLE001
        return [f"fórmula «{f['id']}»: no se pudo cargar el módulo ({e})"]
    for caso in f["casos_prueba"]:
        try:
            main = mod.calcular(**caso["entrada"])
            det = mod.detalle(**caso["entrada"])
        except Exception as e:  # noqa: BLE001
            fallos.append(f"Python: caso {caso['entrada']} falla ({type(e).__name__}: {e})")
            continue
        fallos += comparar_con_esperado(det, caso, main, "Python")
    return fallos


# ------------------------------------------------------------------ JavaScript de la página
def extraer_scripts(html: str) -> list[str]:
    """Contenido de los <script id="calc-datos"> y <script id="calc-puro"> de la página (en ese orden)."""
    out = []
    for sid in ("calc-datos", "calc-puro"):
        m = re.search(rf'<script id="{sid}">(.*?)</script>', html, re.S)
        if m:
            out.append(m.group(1))
    return out


RUNNER_JS = r"""
const vm = require('vm'), fs = require('fs');
const { scripts, casos } = JSON.parse(fs.readFileSync(0, 'utf8'));
const ctx = vm.createContext({});
for (const s of scripts) vm.runInContext(s, ctx);
const out = casos.map(e => ({ r: vm.runInContext('calcular', ctx)(e), d: vm.runInContext('detalle', ctx)(e) }));
process.stdout.write(JSON.stringify(out));
"""


def ejecutar_js(scripts: list[str], entradas: list[dict]) -> list[dict]:
    r = subprocess.run(["node", "-e", RUNNER_JS], input=json.dumps({"scripts": scripts, "casos": entradas}),
                       capture_output=True, text=True, timeout=120)
    if r.returncode:
        raise RuntimeError((r.stderr.strip().splitlines() or ["error de node"])[-1])
    return json.loads(r.stdout)


def probar_js(html: str, f: dict) -> list[str]:
    """Ejecuta con node el JS de la página con los casos de prueba: debe dar el esperado y lo mismo que el módulo Python."""
    scripts = extraer_scripts(html)
    if len(scripts) < 1 or 'id="calc-puro"' not in html:
        return ['la página no contiene el bloque <script id="calc-puro"> con el cálculo']
    try:
        mod = cargar_modulo(f)
        res = ejecutar_js(scripts, [c["entrada"] for c in f["casos_prueba"]])
    except Exception as e:  # noqa: BLE001
        return [f"no se pudo ejecutar el JavaScript de la página ({e})"]
    fallos = []
    for caso, o in zip(f["casos_prueba"], res):
        fallos += comparar_con_esperado(o["d"] or {}, caso, o["r"], "JavaScript")
        try:
            r = _iguales(mod.detalle(**caso["entrada"]), o["d"] or {})
        except Exception as e:  # noqa: BLE001
            r = f"el módulo Python falla ({e})"
        if r:
            fallos.append(f"JavaScript y Python difieren en el caso {caso['entrada']}: {r}")
    return fallos


# ------------------------------------------------------------------ cifras citables
def _numeros(x, out: list[float]):
    if isinstance(x, bool) or x is None:
        return
    if isinstance(x, (int, float)):
        out += [float(x), abs(float(x))]
    elif isinstance(x, dict):
        for v in x.values():
            _numeros(v, out)
    elif isinstance(x, list):
        for v in x:
            _numeros(v, out)


def cifras_citables(f: dict) -> list[float]:
    """Números que el texto puede citar: entradas, esperados y resultados de los casos de prueba (módulo Python) y los
    números del texto de la fórmula y de la fuente (años de publicación, constantes de la fórmula)."""
    out: list[float] = []
    mod = cargar_modulo(f)
    for c in f["casos_prueba"]:
        _numeros(c["entrada"], out)
        _numeros(c["esperado"], out)
        _numeros(c.get("esperado_detalle"), out)
        try:
            _numeros(mod.detalle(**c["entrada"]), out)
        except Exception:  # noqa: BLE001
            pass
    for txt in [f.get("formula", ""), f.get("fuente", "")] + list(f.get("referencias") or []):
        out += [abs(v) for _, v, _ in numeros_en_texto(txt)]
    return out


# ------------------------------------------------------------------ datos oficiales que incrusta la calculadora de vivienda
def datos_vivienda(n_periodos: int = 8) -> dict:
    """Datos de data/vivienda_valor_tasado*.json que se incrustan en la página como JSON (sin red): los últimos
    `n_periodos` trimestres de España, comunidades, provincias y municipios con dato. Devuelve {datos, fuentes, periodo}."""
    import vivienda as V
    from catalogo import nombre_para_slug
    D = V.cargar()
    ult = D["ultimo_vt"]
    periodos = [V.desplazar(ult, k) for k in range(n_periodos - 1, -1, -1)]

    def arr(serie):
        return [(serie.get(p) or {}).get("valor") for p in periodos]

    zonas = {"ES": {"n": "España", "t": "nacional"}}
    for z in D["zonas"].values():
        if z["tipo"] == "ccaa":
            zonas[z["id"]] = {"n": z["nombre"], "t": "ccaa", "prov": [f"P{c}" for c in z["provincias"]]}
        elif z["tipo"] == "provincia":
            zonas[z["id"]] = {"n": nombre_para_slug(z["nombre"]), "t": "provincia", "ca": z["ccaa"],
                              "s": z.get("equivale_a", z["id"])}
    vt = {k: {sid: arr(s) for sid, s in D["vt"][k].items() if sid != "CEML"} for k in ("total", "hasta5", "mas5")}
    muni = {cod: {"n": nombre_para_slug(m["nombre"]), "p": m["provincia"], "v": arr(D["vm"][cod])}
            for cod, m in D["munis"].items() if cod in D["vm"]}
    fuentes = [D["vt_fuente"]["total"], D["vt_fuente"]["hasta5"], D["vt_fuente"]["mas5"], D["vm_fuente"]]
    return {"datos": {"ultimo": ult, "periodos": periodos, "zonas": zonas, "vt": vt, "muni": muni},
            "fuentes": fuentes, "periodo": ult}


# ------------------------------------------------------------------ datos de la calculadora de IPC (INE)
MESES = ("enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre")


def periodo_txt(p: str) -> str:
    """Periodo de los datos en texto: trimestre «AAAAT#» -> «2.º trimestre de 2026»; mes «AAAA-MM» -> «diciembre de 2025»."""
    if re.fullmatch(r"\d{4}-\d{2}", p or ""):
        return f"{MESES[int(p[5:]) - 1]} de {p[:4]}"
    if re.fullmatch(r"\d{4}(-\d{4})?", p or ""):  # solo año o rango de años (p. ej. tablas de la OMS de 2006 y 2007)
        return p.replace("-", "–")
    return f"{p[-1]}.º trimestre de {p[:4]}"


MESES_LOC = {
    "en": "January February March April May June July August September October November December".split(),
    "de": "Januar Februar März April Mai Juni Juli August September Oktober November Dezember".split(),
    "fr": "janvier février mars avril mai juin juillet août septembre octobre novembre décembre".split(),
    "it": "gennaio febbraio marzo aprile maggio giugno luglio agosto settembre ottobre novembre dicembre".split(),
}
PREFIJO_DATOS = {"en": "Data: {}.", "de": "Daten: {}.", "fr": "Données : {}.", "it": "Dati: {}."}
TRIMESTRE_LOC = {"en": "Q{q} {a}", "de": "{q}. Quartal {a}", "fr": "{q}e trimestre {a}", "it": "{q}º trimestre {a}"}


def frase_periodo(p: str, loc: str = "es") -> str:
    """«Datos de diciembre de 2025.» en el idioma de la página (en-us/en-gb → en)."""
    if loc == "es":
        return f"Datos {de_periodo(p)}."
    l = loc.split("-")[0]
    if re.fullmatch(r"\d{4}-\d{2}", p or ""):
        t = f"{MESES_LOC[l][int(p[5:]) - 1]} {p[:4]}"
    elif re.fullmatch(r"\d{4}(-\d{4})?", p or ""):
        t = p.replace("-", "–")
    else:
        t = TRIMESTRE_LOC[l].format(q=p[-1], a=p[:4])
    return PREFIJO_DATOS[l].format(t)


def de_periodo(p: str) -> str:
    """«del 2.º trimestre de 2026» o «de diciembre de 2025» (para «Datos del…»)."""
    return ("de " if re.fullmatch(r"\d{4}(-\d{2}|-\d{4})?", p or "") else "del ") + periodo_txt(p)


def _datos_ipc(fichero: str, id_fuente: str) -> dict:
    """Índices mensuales de data/<fichero>.json (formato de ipc_espana.json) como DATOS = {primero:"AAAA-MM", ultimo:"AAAA-MM",
    v:[índices consecutivos; null en un mes que el organismo no publicó y que el fichero declara en «meses_sin_dato»]}.
    Devuelve {datos, fuentes, periodo} (periodo = último mes)."""
    d = leer_json(RAIZ / "data" / fichero)
    serie = d["series"][0]
    obs = serie["observaciones"]
    primero, ultimo = obs[0]["periodo"], obs[-1]["periodo"]
    ordinal = lambda p: int(p[:4]) * 12 + int(p[5:]) - 1  # noqa: E731
    por_mes = {o["periodo"]: o["valor"] for o in obs}
    todos = [f"{o // 12}-{o % 12 + 1:02d}" for o in range(ordinal(primero), ordinal(ultimo) + 1)]
    assert [m for m in todos if m not in por_mes] == sorted(d.get("meses_sin_dato", [])), f"{fichero}: meses salteados no declarados"
    assert len(por_mes) == len(obs), f"{fichero}: periodos repetidos"
    fu = serie["fuente"]
    fuente = {"id": id_fuente, "organismo": fu["organismo"], "operacion": fu["operacion"],
              "tabla": f"Serie {fu['serie']}: «{serie['nombre']}», {d['unidad']}", "unidad": d["unidad"],
              "url": fu["url"], "url_pagina": fu["url_pagina"], "licencia": fu["licencia"], "cita": fu["cita"],
              "fecha_descarga": fu["fecha_descarga"], "ultima_actualizacion_fuente": fu["ultima_actualizacion_fuente"],
              "sha256": fu["sha256"]}
    return {"datos": {"primero": primero, "ultimo": ultimo, "v": [por_mes.get(m) for m in todos]}, "fuentes": [fuente], "periodo": ultimo}


def datos_ipc_espana() -> dict:
    """IPC general nacional de España (INE, data/ipc_espana.json) para la calculadora de inflación."""
    return _datos_ipc("ipc_espana.json", "ine_ipc_general_nacional")


# Variantes por país de la calculadora de inflación: conjunto de «usa_datos» -> (fichero de data/, id de la fuente)
IPC_PAISES = {"ipc_eeuu": ("ipc_eeuu.json", "bls_cpi_u"), "ipc_reino_unido": ("ipc_reino_unido.json", "ons_cpi_d7bt"),
              "ipc_alemania": ("ipc_alemania.json", "destatis_vpi"), "ipc_francia": ("ipc_francia.json", "insee_ipc"),
              "ipc_italia": ("ipc_italia.json", "istat_nic")}


def datos_ipc_pais(conjunto: str) -> dict:
    return _datos_ipc(*IPC_PAISES[conjunto])


def datos_bce_tipos_cambio() -> dict:
    """Tipos de cambio de referencia del euro del BCE (data/bce_tipos_cambio.json) para el conversor de divisas, como
    DATOS = {ultimo:"AAAA-MM-DD", monedas:["AUD",...], fechas:[fechas publicadas en orden], v:[[unidades de cada divisa por 1 EUR, en el orden de
    «monedas»] por fecha]}. El euro (tipo 1) no se incluye. Devuelve {datos, fuentes, periodo}, con el periodo = mes de la última fecha."""
    d = leer_json(RAIZ / "data" / "bce_tipos_cambio.json")
    serie = d["series"][0]
    obs = serie["observaciones"]
    monedas = list(d["monedas"])
    fechas = [o["periodo"] for o in obs]
    assert fechas == sorted(set(fechas)), "fechas del BCE repetidas o desordenadas"
    fu = serie["fuente"]
    fuente = {"id": "bce_tipos_referencia", "organismo": fu["organismo"], "operacion": fu["operacion"],
              "tabla": f"{serie['nombre']}: {d['unidad']}, del {fechas[0]} al {fechas[-1]}", "unidad": d["unidad"],
              "url": fu["url"], "url_pagina": fu["url_pagina"], "licencia": fu["licencia"], "cita": fu["cita"],
              "fecha_descarga": fu["fecha_descarga"], "ultima_actualizacion_fuente": fu["ultima_actualizacion_fuente"],
              "sha256": fu["sha256"]}
    return {"datos": {"ultimo": fechas[-1], "monedas": monedas, "fechas": fechas, "v": [[o[m] for m in monedas] for o in obs]},
            "fuentes": [fuente], "periodo": fechas[-1][:7]}


def datos_euribor_bde() -> dict:
    """Euríbor a 12 meses, media mensual en % (data/euribor_12m_bde.json, Banco de España) que incrusta la calculadora de revisión
    de hipoteca como DATOS = {primero:"AAAA-MM", ultimo:"AAAA-MM", v:[valores consecutivos]}. Devuelve {datos, fuentes, periodo}."""
    d = leer_json(RAIZ / "data" / "euribor_12m_bde.json")
    serie = d["series"][0]
    obs = serie["observaciones"]
    primero, ultimo = obs[0]["periodo"], obs[-1]["periodo"]
    ordinal = lambda p: int(p[:4]) * 12 + int(p[5:]) - 1  # noqa: E731
    assert [ordinal(o["periodo"]) for o in obs] == list(range(ordinal(primero), ordinal(ultimo) + 1)), "Euríbor con meses salteados"
    fu = serie["fuente"]
    fuente = {"id": "bde_euribor_12m", "organismo": fu["organismo"], "operacion": fu["estadistica"],
              "tabla": f"Serie {fu['serie']}: «{serie['nombre']}», {d['unidad']}", "unidad": d["unidad"],
              "url": fu["url"], "url_pagina": fu["url_pagina"], "licencia": fu["licencia"], "cita": fu["cita"],
              "fecha_descarga": fu["fecha_descarga"], "ultima_actualizacion_fuente": ultimo, "sha256": fu["sha256"]}
    return {"datos": {"primero": primero, "ultimo": ultimo, "v": [o["valor"] for o in obs]}, "fuentes": [fuente], "periodo": ultimo}


def datos_who_crecimiento() -> dict:
    """Parámetros L, M, S de los Patrones de Crecimiento Infantil de la OMS (data/who_crecimiento_lms.json) que incrusta la calculadora
    de percentil de peso y talla como DATOS = {peso:{nino:[[L,M,S] por mes 0..60], nina:[...]}, talla:{nino:[...], nina:[...]}}.
    La talla une la longitud (meses 0 a 23) y la estatura de pie (meses 24 a 60). Devuelve {datos, fuentes, periodo}."""
    d = leer_json(RAIZ / "data" / "who_crecimiento_lms.json")
    datos = {"peso": {}, "talla": {}}
    fuentes = []
    for s in d["series"]:
        if s["indicador"] not in datos:  # las series de IMC las incrusta datos_who_imc
            continue
        fu = s["fuente"]
        tabla = datos[s["indicador"]].setdefault(s["sexo"], [])
        assert len(tabla) == s["filas"][0]["mes"], "tablas de la OMS no consecutivas"
        for o in s["filas"]:
            assert o["mes"] == len(tabla), "mes salteado en la tabla de la OMS"
            tabla.append([o["L"], o["M"], o["S"]])
        fuentes.append({"id": "oms_" + s["id"], "organismo": fu["organismo"], "operacion": fu["estadistica"],
                        "tabla": f"{s['nombre']}", "unidad": d["unidad"], "url": fu["url"], "url_pagina": fu["url_pagina"],
                        "licencia": fu["licencia"], "cita": fu["cita"], "fecha_descarga": fu["fecha_descarga"],
                        "ultima_actualizacion_fuente": fu["ultima_actualizacion_fuente"], "sha256": fu["sha256"]})
    for ind in datos.values():
        for t in ind.values():
            assert len(t) == 61, "faltan meses en las tablas de la OMS"
    return {"datos": datos, "fuentes": fuentes, "periodo": "2006"}


def datos_who_imc() -> dict:
    """IMC para la edad de la OMS (data/who_crecimiento_lms.json, series «imc»): Patrones de Crecimiento Infantil 2006 (meses 0 a 60) y
    Referencia 2007 de 5 a 19 años (meses 61 a 228). Incrusta DATOS = {imc:{nino:[[L,M,S] por mes 0..228], nina:[...]}}.
    Devuelve {datos, fuentes, periodo}."""
    d = leer_json(RAIZ / "data" / "who_crecimiento_lms.json")
    datos = {"imc": {}}
    fuentes = []
    for s in d["series"]:
        if s["indicador"] != "imc":
            continue
        fu = s["fuente"]
        tabla = datos["imc"].setdefault(s["sexo"], [])
        for o in s["filas"]:
            assert o["mes"] == len(tabla), "mes salteado en la tabla de IMC de la OMS"
            tabla.append([o["L"], o["M"], o["S"]])
        fuentes.append({"id": "oms_" + s["id"], "organismo": fu["organismo"], "operacion": fu["estadistica"],
                        "tabla": f"{s['nombre']}", "unidad": d["unidad"], "url": fu["url"], "url_pagina": fu["url_pagina"],
                        "licencia": fu["licencia"], "cita": fu["cita"], "fecha_descarga": fu["fecha_descarga"],
                        "ultima_actualizacion_fuente": fu["ultima_actualizacion_fuente"], "sha256": fu["sha256"]})
    for t in datos["imc"].values():
        assert len(t) == 229, "faltan meses en las tablas de IMC de la OMS"
    return {"datos": datos, "fuentes": fuentes, "periodo": "2006-2007"}


def conjunto_datos(f: dict) -> str | None:
    """Qué conjunto de datos incrusta la calculadora: None (ninguno), «vivienda», «ipc_espana», «euribor_bde» o «who_crecimiento».
    `usa_datos` puede ser true (= vivienda, compatibilidad), un nombre («ipc_espana») o la lista de ficheros de data/."""
    u = f.get("usa_datos")
    if not u:
        return None
    if u is True:
        return "vivienda"
    nombres = [u] if isinstance(u, str) else list(u)
    for n in nombres:
        n = n.removesuffix(".json")
        if n.startswith("vivienda"):
            return "vivienda"
        if n == "ipc_espana":
            return "ipc_espana"
        if n in IPC_PAISES:
            return n
        if n in ("bce_tipos_cambio", "bce_fx"):
            return "bce_tipos_cambio"
        if n in ("euribor_bde", "euribor_12m_bde"):
            return "euribor_bde"
        if n in ("who_crecimiento", "who_crecimiento_lms"):
            return "who_crecimiento"
        if n in ("who_imc", "who_imc_edad"):
            return "who_imc"
    raise ValueError(f"{f.get('id')}: conjunto de datos desconocido en usa_datos: {u!r}")


def datos_calculadora(f: dict) -> dict | None:
    """Despacha al cargador de datos que pide la fórmula (None si no usa datos): {datos, fuentes, periodo}."""
    c = conjunto_datos(f)
    return None if c is None else ({"vivienda": datos_vivienda, "ipc_espana": datos_ipc_espana, "euribor_bde": datos_euribor_bde,
                                          "who_crecimiento": datos_who_crecimiento, "who_imc": datos_who_imc,
                                          "bce_tipos_cambio": datos_bce_tipos_cambio}.get(c) or (lambda: datos_ipc_pais(c)))()


def periodo_brief(f: dict) -> str:
    """Periodo de los datos para el brief («no_aplica» si la calculadora no usa datos)."""
    c = conjunto_datos(f)
    if c is None:
        return "no_aplica"
    if c == "vivienda":
        import vivienda as V
        return V.cargar()["ultimo_vt"]
    return datos_calculadora(f)["periodo"]
