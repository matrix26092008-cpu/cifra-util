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
