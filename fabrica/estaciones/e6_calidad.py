#!/usr/bin/env python3
"""Estación 6 · Control de calidad BLOQUEANTE.

Una pieza solo se aprueba si pasa TODAS las comprobaciones; si falla alguna se rechaza y se anotan
todos los motivos (trabajo/<lote>/<pieza>/calidad.json y registro.json).

  1. fuente_y_fecha   La página enlaza cada fuente usada, con su fecha de actualización y el trimestre.
  2. aviso            Contiene «Referencia orientativa, no es una tasación.» (vivienda).
  3. tests            Pasan los tests del proyecto (Python + Node). Se ejecutan una vez por lote.
  4. cifras           Cada número del texto redactado existe en los datos oficiales de la pieza.
  5. texto_unico      Similitud (shingles de palabras) con cualquier otra página ≤ umbral.
  6. sin_duplicados   Ni el tema, ni el slug, ni el título están ya aprobados/empaquetados.
  7. longitud         Texto dentro de los límites de palabras.
  8. terminos         No menciona portales inmobiliarios.
  9. html_seguro      Sin recursos externos, sin cookies; anuncios y banner desactivados.
 10. formula          Pensiones/impuestos: fórmula registrada en formulas_verificadas.json con
                      URL del BOE/AEAT, artículo, vigencia en curso y casos de prueba que pasan.
"""
from html import escape
import importlib.util
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlparse

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "lib"))
from catalogo import catalogo  # noqa: E402
from fabrica_comun import (FABRICA, RAIZ, activas, ahora, arrancar, escribir_json, hoy, leer_json,  # noqa: E402
                           normaliza, numeros_en_texto, rechazar)

DOMINIOS_FORMULA = {"www.boe.es", "boe.es", "sede.agenciatributaria.gob.es", "www.agenciatributaria.es", "www.seg-social.es"}


# ------------------------------------------------------------------ comprobaciones
def c_fuente_y_fecha(html, datos):
    f = datos["ficha"]
    fallos = []
    for k in ("fuente_vt", "fuente_suelo_total", "fuente_suelo_tramo", "fuente_poblacion"):
        fu = f.get(k)
        if not fu or (k.startswith("fuente_suelo") and not f.get(k.replace("fuente_", ""))):
            continue
        if not all(u in html or escape(u) in html for u in (fu["url"], fu["url_pagina"])):
            fallos.append(f"falta el enlace a la fuente {fu['id']}")
        fecha = fu.get("ultima_actualizacion_fuente") or (f["poblacion"]["periodo"] if k == "fuente_poblacion" else None)
        if not fecha:
            fallos.append(f"la fuente {fu['id']} no tiene fecha de actualización ni de referencia")
            continue
        a, m, d = fecha[:10].split("-")
        if f"{d}/{m}/{a}" not in html:
            fallos.append(f"falta la fecha de actualización o referencia de {fu['id']}")
    p = f["periodo"]
    if f"{p[-1]}.º trimestre de {p[:4]}" not in html:
        fallos.append("no se indica el trimestre de los datos")
    return fallos


def c_aviso(html, cfg):
    return [] if cfg["aviso_obligatorio"] in html else ["falta el aviso «Referencia orientativa, no es una tasación.»"]


def redondeo(x, dec):
    """Redondeo «mitad hacia arriba» (el de uso común), no el bancario de round()."""
    from decimal import ROUND_HALF_UP, Decimal
    return float(Decimal(repr(x)).quantize(Decimal(1).scaleb(-dec), rounding=ROUND_HALF_UP))


def c_cifras(texto, citables, cfg):
    fallos = []
    lo, hi = cfg["anyos_libres"]
    for lit, v, dec in numeros_en_texto(texto):
        a = abs(v)
        if dec == 0 and (a <= cfg["enteros_libres_hasta"] or (lo <= a <= hi and a == int(a))):
            continue
        if any(redondeo(c, dec) == a or redondeo(c, dec) == v for c in citables):
            continue
        fallos.append(f"cifra «{lit}» no está en los datos oficiales de la pieza")
    return fallos


def shingles(texto, n):
    w = normaliza(texto).split()
    return {" ".join(w[i:i + n]) for i in range(max(0, len(w) - n + 1))}


def similitud(a, b):
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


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


def c_terminos(texto, cfg):
    t = texto.lower()
    return [f"menciona «{x}»" for x in cfg["terminos_prohibidos"] if x in t]


def c_html_seguro(html):
    fallos = []
    for patron in ('src="http', "src='http", '<link rel="stylesheet"', "fetch(", "XMLHttpRequest", "document.cookie", "<iframe"):
        if patron in html:
            fallos.append(f"HTML contiene {patron}")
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


# ------------------------------------------------------------------ estación
def main():
    esp, a = arrancar("e6")
    d = esp.dir_lote(a.lote)
    piezas = esp.piezas(d.name)
    temas = catalogo()
    cfg = esp.config["calidad"]
    pendientes = activas(piezas)
    fallos_tests = ejecutar_tests() if pendientes else []
    if pendientes:
        esp.log("e6", "info" if not fallos_tests else "error", "Tests del proyecto: " + ("OK" if not fallos_tests else "; ".join(fallos_tests)))
    else:
        esp.log("e6", "info", "No hay piezas que revisar en este lote.")
    aprobadas_lote = {}
    n_ok = 0
    for p in pendientes:
        p["estacion"] = "e6"
        t = temas[p["tema"]]
        informe = {"pieza": p["id"], "fecha": hoy(), "comprobaciones": {}}
        if t["categoria"] in ("pensiones", "impuestos"):
            informe["comprobaciones"]["formula"] = c_formula(t)
        html_p = d / p["id"] / "index.html"
        if not html_p.exists():
            informe["comprobaciones"]["construccion"] = ["no hay página construida"]
        else:
            html = html_p.read_text(encoding="utf-8")
            texto = (d / p["id"] / "texto.txt").read_text(encoding="utf-8")
            datos = leer_json(d / p["id"] / "datos.json")
            meta = leer_json(d / p["id"] / "redaccion_meta.json", {})
            texto_total = " ".join([meta.get("titulo", ""), meta.get("descripcion", ""), meta.get("entradilla", ""), texto])
            otros = textos_existentes(esp, p["slug"])
            otros.update(aprobadas_lote)
            unico, peor = c_texto_unico(texto, otros, cfg)
            reg = esp.registro()
            dup = []
            for r in reg:
                if r["id"] == p["id"] or r["estado"] not in ("aprobada", "empaquetada"):
                    continue
                if r["tema"] == p["tema"] or r["slug"] == p["slug"]:
                    dup.append(f"el tema ya está producido en la pieza {r['id']}")
                elif r.get("titulo") and normaliza(r["titulo"]) == normaliza(meta.get("titulo", "")):
                    dup.append(f"título idéntico al de la pieza {r['id']}")
            informe["comprobaciones"].update({
                "fuente_y_fecha": c_fuente_y_fecha(html, datos),
                "aviso": c_aviso(html, cfg),
                "tests": fallos_tests,
                "cifras": c_cifras(texto_total, datos["cifras_citables"], cfg),
                "texto_unico": unico,
                "sin_duplicados": dup,
                "longitud": c_longitud(texto, cfg),
                "terminos": c_terminos(texto_total, cfg),
                "html_seguro": c_html_seguro(html),
            })
            informe["similitud_maxima"] = {"valor": round(peor[0], 3), "con": peor[1]}
            n_cifras = len(numeros_en_texto(texto_total))
            informe["cifras_verificadas"] = {"total": n_cifras, "ok": n_cifras - len(informe["comprobaciones"]["cifras"])}
        fallos = [f"{k}: {m}" for k, ms in informe["comprobaciones"].items() for m in ms]
        informe["resultado"] = "rechazada" if fallos else "aprobada"
        escribir_json(d / p["id"] / "calidad.json", informe)
        p["fecha_qc"] = ahora()  # momento del veredicto (aprobada o rechazada)
        if fallos:
            rechazar(p, "e6", " | ".join(fallos))
            esp.log("e6", "error", f"{p['slug']} RECHAZADA: {p['motivo']}")
        else:
            # Aprobada por el control de calidad, pero NO se empaqueta: espera tu decisión (estación 7)
            p["estado"] = "aprobada"
            p["estacion"] = "e7"
            p["aprobada_qc"] = True
            p["motivo"] = None
            aprobadas_lote[p["slug"]] = texto
            n_ok += 1
            esp.log("e6", "ok", f"{p['slug']} aprobada (similitud máx. {informe['similitud_maxima']['valor']}); espera tu decisión")
        esp.anotar_registro(p)
    esp.guardar_piezas(piezas, d.name)
    esp.estacion("e6", "ok", n_ok)
    return 0


if __name__ == "__main__":
    sys.exit(main())
