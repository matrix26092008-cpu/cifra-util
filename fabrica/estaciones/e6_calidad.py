#!/usr/bin/env python3
"""Estación 6 · ROBOT INSPECTOR (control de calidad bloqueante con semáforo).

Cada pieza recibe un veredicto con criterios objetivos escritos en fabrica/config.json → «robot»:
  VERDE  todas las comprobaciones pasan con resultado claro → se empaqueta y sale sola (con el tope diario).
  ÁMBAR  alguna comprobación es dudosa o no concluyente (fuente no verificable, fecha ausente, fórmula sin
         verificar, texto demasiado parecido, fallo de un script…) o la categoría exige tu OK (pensiones,
         impuestos) → espera TU decisión en el panel. No se publica sin ella.
  ROJO   alguna comprobación falla con claridad (cifra que no está en los datos oficiales, duplicado, falta el
         aviso, SEO incorrecto…) → rechazada, con el motivo anotado. Si hay rojo y ámbar a la vez, manda el rojo.
Todo queda en trabajo/<lote>/<pieza>/calidad.json y en el historial de fabrica/registro.json (auditoría).

Comprobaciones (las 7 primeras son las que el panel enseña en la lista del robot):
  fuente_oficial  Cada fuente usada está enlazada y su dominio está en «robot.dominios_oficiales».
  fecha_vigencia  Cada fuente tiene fecha de actualización o referencia, la página la muestra y dice el
                  trimestre; la descarga no tiene más de «datos.max_dias_desde_descarga» días.

  (antes «fuente_y_fecha»: ahora son las dos anteriores)
  2. aviso            Contiene «Referencia orientativa, no es una tasación.» (vivienda).
  3. tests            Pasan los tests del proyecto (Python + Node). Se ejecutan una vez por lote.
  4. cifras           Cada número del texto redactado existe en los datos oficiales de la pieza.
  5. texto_unico      Similitud (shingles de palabras) con cualquier otra página ≤ «robot.similitud_duda».
  6. sin_duplicados   Ni el tema, ni el slug, ni el título están ya aprobados/empaquetados.
  7. longitud         Texto dentro de los límites de palabras.
  8. terminos         No menciona portales inmobiliarios.
  9. html_seguro      Sin recursos externos, sin cookies; anuncios y banner desactivados.
 10. formula          Pensiones/impuestos: fórmula registrada en formulas_verificadas.json con
                      URL del BOE/AEAT, artículo, vigencia en curso y casos de prueba que pasan.
 12. calculadoras     (categoría «calculadoras», ver fabrica/CALCULADORAS.md) formula_calc, js_calc, nota_metodo y las
                      comprobaciones anteriores adaptadas: TODO fallo es ROJO. Casos de prueba en Python y en el JS de la página.
 11. seo              <html lang="es">, <title>, título ≤ máx., meta description dentro de límites, un solo <h1>.
"""
import datetime as dt
import json
from html import escape, unescape
import importlib.util
import re
import functools
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlparse

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "lib"))
import calculadoras as calc  # noqa: E402
import idiomas  # noqa: E402
import vivienda_intl as VI  # noqa: E402
from catalogo import catalogo  # noqa: E402
from fabrica_comun import (FABRICA, RAIZ, activas, ahora, arrancar, escribir_json, hoy, leer_json,  # noqa: E402
                           normaliza, numeros_en_texto, rechazar)

DOMINIOS_FORMULA = {"www.boe.es", "boe.es", "sede.agenciatributaria.gob.es", "www.agenciatributaria.es", "www.seg-social.es"}


# ------------------------------------------------------------------ comprobaciones
def _fuentes(datos):
    f = datos["ficha"]
    for k in ("fuente_vt", "fuente_suelo_total", "fuente_suelo_tramo", "fuente_poblacion"):
        fu = f.get(k)
        if not fu or (k.startswith("fuente_suelo") and not f.get(k.replace("fuente_", ""))):
            continue
        yield k, fu


def c_fuente_oficial(html, datos, rcfg):
    """Cada fuente está enlazada en la página y su dominio es oficial (lista cerrada en config.json)."""
    fallos = []
    dominios = set(rcfg["dominios_oficiales"])
    for _, fu in _fuentes(datos):
        for campo in ("url", "url_pagina"):
            u = fu.get(campo)
            if not u:
                fallos.append(f"ROJO: la fuente {fu.get('id')} no tiene «{campo}»")
                continue
            if urlparse(u).hostname not in dominios:
                fallos.append(f"la fuente {fu.get('id')} enlaza a un dominio no oficial ({urlparse(u).hostname})")
            if u not in html and escape(u) not in html:
                fallos.append(f"ROJO: la página no enlaza la fuente {fu.get('id')}")
    if not list(_fuentes(datos)):
        fallos.append("ROJO: la pieza no declara ninguna fuente")
    return list(dict.fromkeys(fallos))


def c_fecha_vigencia(html, datos, max_dias):
    """Fecha de actualización (o de referencia) de cada fuente visible en la página, trimestre indicado y
    datos descargados hace no más de `max_dias` días."""
    f = datos["ficha"]
    fallos = []
    for k, fu in _fuentes(datos):
        fecha = fu.get("ultima_actualizacion_fuente") or (f["poblacion"]["periodo"] if k == "fuente_poblacion" else None)
        if not fecha:
            fallos.append(f"la fuente {fu['id']} no tiene fecha de actualización ni de referencia")
            continue
        if _fecha_es(fecha) not in html:
            fallos.append(f"falta la fecha de actualización o referencia de {fu['id']}")
        desc = fu.get("fecha_descarga")
        if not desc:
            fallos.append(f"la fuente {fu['id']} no tiene fecha de descarga")
        elif (dt.date.fromisoformat(hoy()) - dt.date.fromisoformat(desc[:10])).days > max_dias:
            fallos.append(f"datos de {fu['id']} descargados hace más de {max_dias} días ({desc[:10]})")
    p = f.get("periodo")
    if not p or f"{p[-1]}.º trimestre de {p[:4]}" not in html:
        fallos.append("no se indica el trimestre de los datos")
    return fallos


def c_seo(html, meta, rcfg, loc="es", alternos=None):
    """Metadatos SEO con límites objetivos (config.json → robot.seo). `loc`: idioma de la página (lang, og:locale);
    `alternos`: pares (hreflang, URL) que la página debe declarar (versiones por país y x-default)."""
    s = rcfg["seo"]
    fallos = []
    lang = idiomas.info(loc)["lang"]
    if not re.search(r'<html[^>]*\blang="' + re.escape(lang) + '"', html):
        fallos.append(f'falta <html lang="{lang}">')
    if loc != "es" and f'property="og:locale" content="{idiomas.info(loc)["og_locale"]}"' not in html:
        fallos.append(f"falta og:locale {idiomas.info(loc)['og_locale']}")
    for h, u in alternos or []:
        if f'<link rel="alternate" hreflang="{h}" href="{escape(u)}">' not in html:
            fallos.append(f"falta el hreflang «{h}» ({u})")
    m = re.search(r"<title>([^<]*)</title>", html)
    if not m:
        fallos.append("falta <title>")
    else:
        n = len(unescape(m.group(1)))
        if not s["min_titulo"] <= n <= s["max_titulo"]:
            fallos.append(f"<title> de {n} caracteres (entre {s['min_titulo']} y {s['max_titulo']})")
    tit = (meta.get("h1") or meta.get("titulo") or "").strip()
    if not tit:
        fallos.append("la redacción no tiene titular (H1)")
    elif len(tit) > s.get("max_h1", 70):
        fallos.append(f"titular de {len(tit)} caracteres (máximo {s.get('max_h1', 70)})")
    m = re.search(r'<meta name="description" content="([^"]*)"', html)
    if not m:
        fallos.append("falta la meta description")
    else:
        n = len(unescape(m.group(1)))
        if not s["min_descripcion"] <= n <= s["max_descripcion"]:
            fallos.append(f"meta description de {n} caracteres (entre {s['min_descripcion']} y {s['max_descripcion']})")
    h1 = len(re.findall(r"<h1\b", html))
    if h1 != 1:
        fallos.append(f"la página tiene {h1} <h1> (debe tener uno)")
    if 'rel="canonical"' not in html:
        fallos.append("falta el enlace canonical")
    for prop in ("og:title", "og:description", "og:url"):
        if f'property="{prop}"' not in html:
            fallos.append(f"falta Open Graph «{prop}»")
    tipos = []
    for bloque in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
        try:
            tipos.append(json.loads(bloque).get("@type"))
        except ValueError:
            fallos.append("JSON-LD no válido")
    if "BreadcrumbList" not in tipos:
        fallos.append("falta el JSON-LD BreadcrumbList")
    if "FAQPage" in tipos and "<details" not in html:
        fallos.append("JSON-LD FAQPage sin preguntas visibles")
    return fallos


def frase_nota(cfg, loc="es"):
    return cfg["aviso_obligatorio"] if loc == "es" else idiomas.info(loc)["frase_nota"]


def c_aviso(html, cfg, loc="es"):
    fr = frase_nota(cfg, loc)
    return [] if fr in html else [f"falta la nota de método («{fr}»)"]


def redondeo(x, dec):
    """Redondeo «mitad hacia arriba» (el de uso común), no el bancario de round()."""
    from decimal import ROUND_HALF_UP, Context, Decimal
    # precisión amplia: con la de serie (28 cifras) un valor enorme (p. ej. 6,022·10^26 partículas) da InvalidOperation
    return float(Decimal(repr(x)).quantize(Decimal(1).scaleb(-dec), rounding=ROUND_HALF_UP, context=Context(prec=700)))


def c_cifras(texto, citables, cfg, loc="es"):
    fallos = []
    lo, hi = cfg["anyos_libres"]
    extraer = numeros_en_texto if loc == "es" else (lambda t: idiomas.numeros_en_texto(t, loc))
    for lit, v, dec in extraer(texto):
        a = abs(v)
        if dec == 0 and (a <= cfg["enteros_libres_hasta"] or (lo <= a <= hi and a == int(a))):
            continue
        if any(redondeo(c, dec) == a or redondeo(c, dec) == v for c in citables):
            continue
        fallos.append(f"cifra «{lit}» no está en los datos oficiales de la pieza")
    return fallos


@functools.lru_cache(maxsize=20000)
def shingles(texto, n):
    """Grupos de n palabras seguidas. Con memoria: cada texto se compara con todos y sería la misma cuenta miles de veces."""
    w = normaliza(texto).split()
    return frozenset(" ".join(w[i:i + n]) for i in range(max(0, len(w) - n + 1)))


def similitud(a, b):
    if not a or not b:
        return 0.0
    comunes = len(a & b)
    return comunes / (len(a) + len(b) - comunes)


def c_texto_unico(texto, otros, cfg):
    s = shingles(texto, cfg["tamano_shingle"])
    peor = max(((similitud(s, shingles(t, cfg["tamano_shingle"])), n) for n, t in otros.items()), default=(0.0, None))
    if peor[0] > cfg["max_similitud"]:
        return [f"texto demasiado parecido a «{peor[1]}» (similitud {peor[0]:.2f} > {cfg['max_similitud']})"], peor
    return [], peor


def c_longitud(texto, cfg):
    n = len(texto.split())
    if n < cfg["min_palabras_texto"]:
        return [f"texto corto: {n} palabras (mínimo {cfg['min_palabras_texto']})"]
    if n > cfg["max_palabras_texto"]:
        return [f"texto largo: {n} palabras (máximo {cfg['max_palabras_texto']})"]
    return []


def c_terminos(texto, cfg, loc="es"):
    t = texto.lower()
    prohibidos = list(cfg["terminos_prohibidos"]) + ([] if loc == "es" else idiomas.prohibidos(loc))
    return [f"menciona «{x}»" for x in prohibidos if x in t]


BEACON_PERMITIDO = "navigator.sendBeacon){try{navigator.sendBeacon('/_c',location.pathname)}"


def c_html_seguro(html):
    fallos = []
    for patron in ('src="http', "src='http", '<link rel="stylesheet"', "fetch(", "XMLHttpRequest", "document.cookie", "<iframe"):
        if patron in html:
            fallos.append(f"HTML contiene {patron}")
    # Único acceso a red permitido: el contador anónimo de visitas, al mismo servidor (ver web/plantilla/base.html).
    if "sendBeacon" in html.replace(BEACON_PERMITIDO, ""):
        fallos.append("HTML contiene un sendBeacon distinto del contador permitido")
    csp = re.findall(r"connect-src([^;\"]*)", html)
    if any(c.split() != ["'self'"] for c in csp) or (BEACON_PERMITIDO in html and not csp):
        fallos.append("la Content-Security-Policy debe permitir solo connect-src 'self' (necesario para el contador)")
    if 'data-hueco="cabecera" data-activo="false"' not in html or 'id="banner-cookies" data-activo="false"' not in html:
        fallos.append("los huecos de anuncio o el banner de cookies no están desactivados")
    if "{{" in html:
        fallos.append("quedan huecos de plantilla sin rellenar")
    return fallos


def c_formula(tema):
    """Pensiones e impuestos: la fórmula debe estar verificada contra BOE/AEAT y vigente."""
    fid = tema.get("requiere_formula")
    if not fid:
        return ["el tema no declara qué fórmula usa"]
    reg = leer_json(FABRICA / "formulas_verificadas.json", {"formulas": []})["formulas"]
    f = next((x for x in reg if x.get("id") == fid), None)
    if not f:
        return [f"fórmula «{fid}» sin verificar contra BOE/AEAT (no figura en formulas_verificadas.json)"]
    fallos = []
    for c in ("norma", "url_oficial", "articulo", "vigencia_desde", "verificado_el", "verificado_por", "modulo", "casos_prueba"):
        if not f.get(c):
            fallos.append(f"fórmula «{fid}»: falta «{c}»")
    if f.get("url_oficial") and urlparse(f["url_oficial"]).hostname not in DOMINIOS_FORMULA:
        fallos.append(f"fórmula «{fid}»: la URL no es del BOE/AEAT/Seguridad Social")
    d = hoy()
    if f.get("vigencia_desde") and f["vigencia_desde"] > d:
        fallos.append(f"fórmula «{fid}»: aún no está vigente ({f['vigencia_desde']})")
    if f.get("vigencia_hasta") and f["vigencia_hasta"] < d:
        fallos.append(f"fórmula «{fid}»: vigencia caducada ({f['vigencia_hasta']})")
    if not fallos:
        ruta = FABRICA / "formulas" / f"{f['modulo']}.py"
        try:
            spec = importlib.util.spec_from_file_location(f["modulo"], ruta)
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            for caso in f["casos_prueba"]:
                r = mod.calcular(**caso["entrada"])
                if abs(r - caso["esperado"]) > 0.005:
                    fallos.append(f"fórmula «{fid}»: caso {caso['entrada']} da {r}, el BOE/AEAT dice {caso['esperado']}")
        except Exception as e:  # noqa: BLE001
            fallos.append(f"fórmula «{fid}»: no se pudo ejecutar ({e})")
    return fallos



# ------------------------------------------------------------------ vivienda de Francia y EE. UU.
def _fuentes_intl(datos):
    f = datos["ficha"]
    return [(k, fu) for k, fu in f.items() if k.startswith("fuente_") and isinstance(fu, dict)]


def c_fuente_intl(html, datos):
    """Cada fuente está enlazada en la página y su dominio es el oficial de su país (data.gouv.fr / census.gov)."""
    fallos = []
    fuentes = _fuentes_intl(datos)
    for _, fu in fuentes:
        for campo in ("url", "url_pagina"):
            u = fu.get(campo)
            if not u:
                fallos.append(f"ROJO: la fuente {fu.get('id')} no tiene «{campo}»")
                continue
            if urlparse(u).hostname not in VI.DOMINIOS_OFICIALES_INTL:
                fallos.append(f"la fuente {fu.get('id')} enlaza a un dominio no oficial ({urlparse(u).hostname})")
            if u not in html and escape(u) not in html:
                fallos.append(f"ROJO: la página no enlaza la fuente {fu.get('id')}")
    if not fuentes:
        fallos.append("ROJO: la pieza no declara ninguna fuente")
    return list(dict.fromkeys(fallos))


def c_fecha_intl(html, datos, max_dias, loc):
    """Fecha de actualización de cada fuente (en el formato del país) y periodo de los datos visibles; descarga no antigua."""
    f = datos["ficha"]
    fallos = []
    for _, fu in _fuentes_intl(datos):
        act, desc = fu.get("ultima_actualizacion_fuente"), fu.get("fecha_descarga")
        if not act:
            fallos.append(f"la fuente {fu['id']} no tiene fecha de actualización")
        elif idiomas.fecha(act, loc) not in html:
            fallos.append(f"falta la fecha de actualización de {fu['id']}")
        if not desc:
            fallos.append(f"la fuente {fu['id']} no tiene fecha de descarga")
        else:
            if idiomas.fecha(desc, loc) not in html:
                fallos.append(f"falta la fecha de descarga de {fu['id']}")
            if (dt.date.fromisoformat(hoy()) - dt.date.fromisoformat(desc[:10])).days > max_dias:
                fallos.append(f"datos de {fu['id']} descargados hace más de {max_dias} días ({desc[:10]})")
    periodo = f.get("periodo")
    if not periodo or str(periodo) not in html:
        fallos.append("no se indica el periodo de los datos")
    return fallos

# ------------------------------------------------------------------ calculadoras
def _rojo(fallos):
    """Los fallos de una calculadora son siempre ROJOS (nada de ámbar): una calculadora que calcula mal no se arregla con un OK."""
    return [m if m.startswith("ROJO:") else "ROJO: " + m for m in fallos]


def c_formula_calc(f, fid):
    """La fórmula está registrada con fuente + URL y sus ≥5 casos de prueba dan el esperado (tolerancia 0,01) en el módulo Python."""
    fallos = calc.validar_registro(f, fid)
    if not fallos:
        fallos = calc.probar_python(f)
    return _rojo(fallos)


def c_js_calc(html, f):
    """Los mismos casos de prueba, ejecutados con node sobre el JavaScript de la PÁGINA, dan el esperado y lo mismo que Python."""
    return _rojo(calc.probar_js(html, f))


def c_fuente_calc(html, f, datos, loc="es"):
    fallos = []
    urls = [f["url_fuente"]] + [fu[c] for fu in datos.get("fuentes_datos") or [] for c in ("url", "url_pagina")]
    for u in urls:
        if u not in html and escape(u) not in html:
            fallos.append(f"la página no enlaza la fuente {u}")
    no_of = "no organismo oficial" if loc == "es" else idiomas.info(loc)["no_oficial"]
    if f["tipo_fuente"] == "publicacion_cientifica" and no_of not in html:
        fallos.append("la fuente es una publicación científica y la página no lo dice (no es un organismo oficial)")
    return _rojo(fallos)


def _fecha_es(iso):
    """Como construir.fecha_es: AAAA-MM-DD -> DD/MM/AAAA, AAAA-MM -> MM/AAAA, AAAA -> AAAA."""
    partes = str(iso)[:10].split("-")
    if len(partes) == 2:
        return f"{partes[1]}/{partes[0]}"
    if len(partes) == 1:
        return partes[0]
    a, m, d = partes
    return f"{d}/{m}/{a}"


def c_fecha_calc(html, f, datos, loc="es"):
    fallos = []
    if idiomas.fecha(f["verificado_el"], loc) not in html:
        fallos.append("falta la fecha en que se comprobó la fórmula")
    for fu in datos.get("fuentes_datos") or []:
        if _fecha_es(fu["ultima_actualizacion_fuente"]) not in html:
            fallos.append(f"falta la fecha de actualización de {fu['id']}")
    p = datos.get("periodo_datos")
    if p and calc.periodo_txt(p) not in html and calc.frase_periodo(p, loc) not in html:
        fallos.append("no se indica el " + ("mes" if "-" in p else "trimestre") + " de los datos")
    return _rojo(fallos)


def c_nota_metodo(html, cfg, f, loc="es"):
    """Nota de método visible y avisos orientativos propios de la calculadora."""
    fallos = []
    m = re.search(r'<p class="nota-metodo">(.*?)</p>', html, re.S)
    if not m:
        fallos.append("falta la nota de método")
    elif frase_nota(cfg, loc) not in m.group(1):
        fallos.append(f"la nota de método no incluye «{frase_nota(cfg, loc)}»")
    if not re.search(r'class="aviso[ "]', html):
        fallos.append("falta el aviso orientativo")
    for a in f.get("avisos_obligatorios") or []:
        if a not in html and escape(a) not in html:
            fallos.append(f"falta el aviso «{a}»")
    return _rojo(fallos)


def ejecutar_tests():
    py = sys.executable
    import os
    if os.environ.get("FABRICA_SIN_E2E"):
        # Ya estamos dentro de la batería de tests (lanzada por otro control de calidad o por publicar.py):
        # volver a lanzarla crearía una recursión. La batería exterior es la que comprueba los tests.
        return []
    entorno = dict(os.environ, FABRICA_SIN_E2E="1")  # evita que el test de punta a punta se llame a sí mismo
    r1 = subprocess.run([py, "-m", "unittest", "discover", "-s", str(RAIZ / "tests")], capture_output=True, text=True, cwd=RAIZ, env=entorno)
    tests_js = sorted(str(p) for p in (RAIZ / "tests").glob("*.test.js"))
    r2 = subprocess.run(["node", "--test", *tests_js], capture_output=True, text=True, cwd=RAIZ)
    fallos = []
    if r1.returncode:
        fallos.append("fallan los tests de Python: " + (r1.stderr.strip().splitlines() or ["?"])[-1])
    if r2.returncode:
        fallos.append("fallan los tests de Node")
    return fallos


def textos_existentes(esp, excluir_slug):
    """Textos ya aprobados/empaquetados (y las páginas del sitio) para medir la originalidad."""
    otros = {}
    for r in esp.registro():
        if r["estado"] in ("aprobada", "empaquetada") and r["slug"] != excluir_slug:
            ruta = esp.redaccion / f"{r['slug']}.md"
            if ruta.exists():
                otros[r["slug"]] = re.sub(r"^---.*?---", "", ruta.read_text(encoding="utf-8"), flags=re.S)
    return otros


# ------------------------------------------------------------------ veredicto del robot
LISTA_ROBOT = [("fuente_oficial", "Fuente oficial"), ("fecha_vigencia", "Fecha de vigencia"),
               ("cifras", "Cifras iguales a las oficiales"), ("texto_unico", "Texto único"),
               ("sin_duplicados", "Sin duplicados"), ("aviso", "Aviso orientativo"), ("seo", "Metadatos SEO")]
EXTRAS = {"formula_calc": "Fórmula y casos de prueba", "js_calc": "Cálculo de la página (JS)", "nota_metodo": "Nota de método y avisos",
          "tests": "Tests del proyecto", "formula": "Fórmula BOE/AEAT", "longitud": "Longitud del texto",
          "terminos": "Términos prohibidos", "html_seguro": "HTML seguro", "construccion": "Construcción",
          "error_script": "Error de un script"}


def veredicto(comprobaciones: dict, categoria: str, rcfg: dict):
    """(semaforo, lista, motivo). Criterios objetivos de config.json → «robot»:
    - una comprobación con fallos es «fallo» si está en «comprobaciones_rojas» o algún mensaje empieza por
      «ROJO:» (sin fuente, texto casi idéntico a otro); si no, «duda» (ámbar);
    - una comprobación de la lista del panel que no se pudo ejecutar es «duda»;
    - rojo si hay algún «fallo»; si no, ámbar si hay alguna «duda» o la categoría está en «siempre_ambar»;
      verde SOLO si todo es «ok»."""
    rojas = set(rcfg["comprobaciones_rojas"])
    lista = []
    for cid, nombre in LISTA_ROBOT + [(k, v) for k, v in EXTRAS.items() if k in comprobaciones]:
        if cid not in comprobaciones:
            res, det = "duda", "no se pudo comprobar"
        elif not comprobaciones[cid]:
            res, det = "ok", ""
        else:
            # Un mensaje que empieza por «ROJO:» es un fallo claro aunque la comprobación sea de las «ámbar»
            forzado = any(m.startswith("ROJO:") for m in comprobaciones[cid])
            res = "fallo" if cid in rojas or forzado else "duda"
            det = "; ".join(m.removeprefix("ROJO: ") for m in comprobaciones[cid])
        lista.append({"id": cid, "nombre": nombre, "resultado": res, "detalle": det})
    fallos = [c for c in lista if c["resultado"] == "fallo"]
    dudas = [c for c in lista if c["resultado"] == "duda"]
    if fallos:
        return "rojo", lista, " | ".join(f"{c['nombre']}: {c['detalle']}" for c in fallos)
    motivos = [f"{c['nombre']}: {c['detalle']}" for c in dudas]
    if categoria in rcfg["siempre_ambar"]:
        motivos.append(f"{categoria.capitalize()}: tu OK es obligatorio aunque todo salga bien")
    if motivos:
        return "ambar", lista, " | ".join(motivos)
    return "verde", lista, None


def _seguro(fn, *args):
    """Ejecuta una comprobación; si el script falla, el resultado es dudoso (ámbar), nunca verde."""
    try:
        return fn(*args)
    except Exception as e:  # noqa: BLE001
        return [f"error del script al comprobar ({type(e).__name__}: {e})"]


def _alternos(t):
    """Versiones por país que la página debe declarar con hreflang (vacío si no hay hermanas)."""
    from construir import config_sitio
    return idiomas.alternos_de(t, catalogo(), config_sitio().get("url_base", "").strip().rstrip("/"))


def revisar_pieza(esp, p, d, t, cfg, rcfg, fallos_tests, extra_textos=None) -> dict:
    """Pasa el robot por una pieza construida en `d`. Devuelve el informe (no cambia la pieza)."""
    informe = {"pieza": p["id"], "fecha": hoy(), "revisado": ahora(), "comprobaciones": {}}
    if t["categoria"] in ("pensiones", "impuestos"):
        informe["comprobaciones"]["formula"] = _seguro(c_formula, t)
    es_calc = t["categoria"] == "calculadoras"
    loc = t.get("idioma") or "es"
    html_p = d / "index.html"
    if not html_p.exists():
        informe["comprobaciones"]["construccion"] = ["no hay página construida"]
    else:
        try:
            html = html_p.read_text(encoding="utf-8")
            texto = (d / "texto.txt").read_text(encoding="utf-8")
            datos = leer_json(d / "datos.json")
            meta = leer_json(d / "redaccion_meta.json", {})
        except Exception as e:  # noqa: BLE001
            informe["comprobaciones"]["error_script"] = [f"no se pudieron leer los ficheros de la pieza ({e})"]
        else:
            texto_total = " ".join([meta.get("titulo", ""), meta.get("descripcion", ""), meta.get("entradilla", ""), texto])
            otros = textos_existentes(esp, p["slug"])
            otros.update(extra_textos or {})
            otros.pop(p["slug"], None)
            try:
                unico, peor = c_texto_unico(texto, otros, dict(cfg, max_similitud=rcfg["similitud_duda"]))
                if peor[0] > cfg["max_similitud"]:
                    unico = [f"ROJO: casi idéntico a «{peor[1]}» (similitud {peor[0]:.2f} > {cfg['max_similitud']}): "
                             "contenido casi igual con otro nombre"]
            except Exception as e:  # noqa: BLE001
                unico, peor = [f"error del script al comprobar ({e})"], (0.0, None)
            dup = []
            for r in esp.registro():
                if r["id"] == p["id"] or r["estado"] not in ("aprobada", "empaquetada"):
                    continue
                if r["tema"] == p["tema"] or r["slug"] == p["slug"]:
                    dup.append(f"el tema ya está producido en la pieza {r['id']}")
                elif r.get("titulo") and normaliza(r["titulo"]) == normaliza(meta.get("h1") or meta.get("titulo", "")):
                    dup.append(f"título idéntico al de la pieza {r['id']}")
            if VI.es_intl(t):
                fuente_ok = _seguro(c_fuente_intl, html, datos)
                fecha_ok = _seguro(c_fecha_intl, html, datos, esp.config["datos"]["max_dias_desde_descarga"], loc)
                aviso_ok = _seguro(c_aviso, html, cfg, loc)
                tests_ok = fallos_tests
            elif es_calc:
                f = calc.formula(t.get("formula"))
                informe["comprobaciones"]["formula_calc"] = _seguro(c_formula_calc, f, t.get("formula") or "?")
                if f:
                    informe["comprobaciones"]["js_calc"] = _seguro(c_js_calc, html, f)
                    informe["comprobaciones"]["nota_metodo"] = _seguro(c_nota_metodo, html, cfg, f, loc)
                fuente_ok = _seguro(c_fuente_calc, html, f, datos, loc) if f else ["ROJO: sin fórmula registrada"]
                fecha_ok = _seguro(c_fecha_calc, html, f, datos, loc) if f else ["ROJO: sin fórmula registrada"]
                aviso_ok = _seguro(c_aviso, html, cfg, loc)
                tests_ok = _rojo(fallos_tests)
            else:
                fuente_ok = _seguro(c_fuente_oficial, html, datos, rcfg)
                fecha_ok = _seguro(c_fecha_vigencia, html, datos, esp.config["datos"]["max_dias_desde_descarga"])
                aviso_ok = _seguro(c_aviso, html, cfg)
                tests_ok = fallos_tests
            informe["comprobaciones"].update({
                "fuente_oficial": fuente_ok,
                "fecha_vigencia": fecha_ok,
                "cifras": _seguro(c_cifras, texto_total, datos["cifras_citables"], cfg, loc),
                "texto_unico": unico,
                "sin_duplicados": dup,
                "aviso": aviso_ok,
                "seo": _seguro(c_seo, html, meta, rcfg, loc, _alternos(t) if es_calc else None),
                "tests": tests_ok,
                "longitud": _seguro(c_longitud, texto, cfg),
                "terminos": _seguro(c_terminos, texto_total, cfg, loc),
                "html_seguro": _seguro(c_html_seguro, html),
            })
            informe["similitud_maxima"] = {"valor": round(peor[0], 3), "con": peor[1]}
            n_cifras = len(numeros_en_texto(texto_total) if loc == "es" else idiomas.numeros_en_texto(texto_total, loc))
            informe["cifras_verificadas"] = {"total": n_cifras, "ok": n_cifras - len(informe["comprobaciones"]["cifras"])}
    sem, lista, motivo = veredicto(informe["comprobaciones"], t["categoria"], rcfg)
    informe.update({"semaforo": sem, "lista": lista, "motivo": motivo,
                    "resultado": "rechazada" if sem == "rojo" else "aprobada"})
    return informe


def evento_robot(informe: dict) -> dict:
    """Entrada de auditoría para el historial de registro.json."""
    return {"fecha": informe["revisado"], "evento": "revision_robot", "semaforo": informe["semaforo"],
            "comprobaciones": {c["id"]: c["resultado"] for c in informe["lista"]},
            "motivo": informe["motivo"], "similitud_maxima": (informe.get("similitud_maxima") or {}).get("valor")}


# ------------------------------------------------------------------ estación
def main():
    esp, a = arrancar("e6")
    d = esp.dir_lote(a.lote)
    piezas = esp.piezas(d.name)
    temas = catalogo()
    cfg = esp.config["calidad"]
    rcfg = esp.config["robot"]
    pendientes = activas(piezas)
    try:
        fallos_tests = ejecutar_tests() if pendientes else []
    except Exception as e:  # noqa: BLE001
        fallos_tests = [f"no se pudieron ejecutar los tests ({e})"]
    if pendientes:
        esp.log("e6", "info" if not fallos_tests else "error", "Tests del proyecto: " + ("OK" if not fallos_tests else "; ".join(fallos_tests)))
    else:
        esp.log("e6", "info", "No hay piezas que revisar en este lote.")
    aprobadas_lote = {}
    n = {"verde": 0, "ambar": 0, "rojo": 0}
    for p in pendientes:
        p["estacion"] = "e6"
        dp = d / p["id"]
        informe = revisar_pieza(esp, p, dp, temas[p["tema"]], cfg, rcfg, fallos_tests, aprobadas_lote)
        escribir_json(dp / "calidad.json", informe)
        p["fecha_qc"] = ahora()  # momento del veredicto
        p["semaforo"] = informe["semaforo"]
        n[informe["semaforo"]] += 1
        if informe["semaforo"] == "rojo":
            rechazar(p, "e6", informe["motivo"])
            esp.log("e6", "error", f"{p['slug']} ROJO (rechazada): {p['motivo']}")
        else:
            # Verde: el empaquetado (estación 7) la aprueba sola. Ámbar: espera TU decisión.
            p["estado"] = "aprobada"
            p["estacion"] = "e7"
            p["aprobada_qc"] = informe["semaforo"] == "verde"
            p["motivo"] = informe["motivo"]
            if (dp / "texto.txt").exists():
                aprobadas_lote[p["slug"]] = (dp / "texto.txt").read_text(encoding="utf-8")
            sim = (informe.get("similitud_maxima") or {}).get("valor")
            if informe["semaforo"] == "verde":
                esp.log("e6", "ok", f"{p['slug']} VERDE (similitud máx. {sim})")
            else:
                esp.log("e6", "aviso", f"{p['slug']} ÁMBAR, espera tu OK: {p['motivo']}")
        esp.anotar_registro(p, evento_robot(informe))
    esp.guardar_piezas(piezas, d.name)
    esp.log("e6", "info", f"Robot: {n['verde']} verdes, {n['ambar']} ámbar, {n['rojo']} rojas")
    esp.estacion("e6", "ok", n["verde"] + n["ambar"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
