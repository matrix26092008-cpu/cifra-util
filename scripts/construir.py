#!/usr/bin/env python3
"""Construye el sitio estático en sitio/ a partir de web/ y data/*.json.

Cada página es un único HTML autónomo: CSS, JS y datos incrustados. Sin dependencias externas
ni peticiones de red (lo impone además una Content-Security-Policy en la plantilla).
Incorpora además las páginas de la fábrica que están en listas_para_publicar/ (ya superaron el control
de calidad) y genera aviso legal, privacidad, 404, robots.txt, sitemap.xml y _headers (Cloudflare Pages).
No publica nada: deja los ficheros en sitio/ (publicar es scripts/publicar.py).

Uso: .venv/bin/python scripts/construir.py
"""
from __future__ import annotations

import datetime as dt
import html
import json
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun import DATA, RAIZ, cargar_json, registro_fuentes  # noqa: E402

WEB = RAIZ / "web"
SITIO = RAIZ / "sitio"
LISTAS = RAIZ / "listas_para_publicar"
CATEGORIAS = {"vivienda": "Vivienda", "calculadoras": "Calculadoras", "pensiones": "Pensiones", "impuestos": "Impuestos"}
PENDIENTE = "[pendiente de completar]"


def config_sitio() -> dict:
    return cargar_json(WEB / "plantilla" / "config.json")


def paginas_fabrica() -> list[dict]:
    """Páginas de listas_para_publicar/ que pueden estar hoy en la web según fabrica/lib/despacho.py:
    solo las que pasaron el robot (verde, o ámbar con tu OK), ya publicadas o dentro del tope de hoy."""
    sys.path.insert(0, str(RAIZ / "fabrica" / "lib"))
    import despacho
    pl = despacho.plan(RAIZ)
    for f in pl["incluir"]:
        if f.get("categoria") not in CATEGORIAS:
            raise SystemExit(f"Ficha con categoría desconocida: {f.get('slug')}")
    print(f"Despacho: {len(pl['incluir']) - len(pl['nuevas_hoy'])} ya publicadas + {len(pl['nuevas_hoy'])} nuevas hoy "
          f"(escalón {pl['escalon_actual']}, tope {pl['tope_hoy']}, ya hoy {pl['publicadas_hoy']}"
          f"{', PUBLICACIÓN EN PAUSA' if pl['pausada'] else ''}); {len(pl['en_espera_tope'])} esperan al tope; "
          f"{len(pl['bloqueadas'])} bloqueadas por la puerta del robot")
    for slug, motivo in list(pl["bloqueadas"].items())[:20]:
        print(f"  · bloqueada {slug}: {motivo}")
    return pl["incluir"]


def orden_p(p: str):
    return (int(p[:4]), int(p[-1]))


def todos_los_periodos(*listas):
    ps = sorted({o for lst in listas for o in lst}, key=orden_p)
    ini, fin = orden_p(ps[0]), orden_p(ps[-1])
    out, (a, t) = [], ini
    while (a, t) <= fin:
        out.append(f"{a}T{t}")
        a, t = (a, t + 1) if t < 4 else (a + 1, 1)
    return out


def serie_compacta(obs, idx, campo="valor"):
    pares = [(o["periodo"], o.get(campo)) for o in obs]
    pares = [(p, v) for p, v in pares if p in idx]
    if not pares:
        return None
    i0 = idx[pares[0][0]]
    i1 = idx[pares[-1][0]]
    v = [None] * (i1 - i0 + 1)
    for p, x in pares:
        v[idx[p] - i0] = x
    while v and v[-1] is None:
        v.pop()
    return {"i": i0, "v": v} if v else None


def fuente_web(meta: dict) -> dict:
    return {
        "organismo": meta["organismo"], "operacion": meta["operacion"], "tabla": meta["tabla"],
        "url": meta["url"], "url_pagina": meta["url_pagina"], "url_metodologia": meta.get("url_metodologia"),
        "act": meta.get("ultima_actualizacion_fuente"), "desc": meta.get("fecha_descarga"), "cita": meta["cita"],
    }


def datos_comparador() -> dict:
    vt = cargar_json(DATA / "vivienda_valor_tasado.json")
    su = cargar_json(DATA / "vivienda_suelo.json")
    vm = cargar_json(DATA / "vivienda_valor_tasado_municipios.json")
    te = cargar_json(DATA / "territorio.json")

    listas = []
    for d in (vt, su, vm):
        for t in d["tablas"].values():
            for s in t["series"]:
                listas.append([o["periodo"] for o in s["observaciones"]])
    periodos = todos_los_periodos(*listas)
    idx = {p: k for k, p in enumerate(periodos)}

    fuentes, orden_f = {}, []

    def reg(t):
        fid = t["fuente"]["id"]
        if fid not in fuentes:
            fuentes[fid] = fuente_web(t["fuente"])
            orden_f.append(fid)

    out_vt = {}
    for k, t in vt["tablas"].items():
        reg(t)
        out_vt[k] = {s["zona"]: serie_compacta(s["observaciones"], idx) for s in t["series"]}
    out_su = {}
    for k, t in su["tablas"].items():
        reg(t)
        if k == "transacciones":
            continue
        out_su[k] = {s["zona"]: serie_compacta(s["observaciones"], idx) for s in t["series"]}
    trans = {s["zona"]: serie_compacta(s["observaciones"], idx) for s in su["tablas"]["transacciones"]["series"]}
    tm = vm["tablas"]["total"]
    reg(tm)
    vtm = {s["municipio"]: serie_compacta(s["observaciones"], idx) for s in tm["series"]}
    tasm = {s["municipio"]: serie_compacta(s["observaciones"], idx, "tasaciones") for s in tm["series"]}
    tp = te["tablas"]["poblacion"]
    reg(tp)
    munis = {m["codigo"]: {"n": m["nombre"], "p": m["provincia"], "pob": m["poblacion"]["valor"],
                           "pobp": m["poblacion"]["periodo"], "tr": m["tramo_suelo"]}
             for m in tp["municipios"] if vtm.get(m["codigo"])}

    zonas = {}
    for z in te["zonas"]:
        d = {"n": z["nombre"], "t": z["tipo"]}
        if z.get("ccaa"):
            d["ca"] = z["ccaa"]
        if z.get("equivale_a"):
            d["eq"] = z["equivale_a"]
        if z.get("provincias"):
            d["pr"] = z["provincias"]
        zonas[z["id"]] = d
    orden_ccaa = sorted([z for z in zonas if zonas[z]["t"] == "ccaa"])
    orden_prov = sorted([z for z in zonas if zonas[z]["t"] == "provincia"], key=lambda z: (zonas[z]["ca"], zonas[z]["n"]))
    return {
        "periodos": periodos,
        "ultimo": {"vt": vt["ultimo_periodo"], "suelo": su["ultimo_periodo"]},
        "zonas": zonas, "orden_ccaa": orden_ccaa, "orden_provincias": orden_prov,
        "vt": out_vt, "suelo": out_su, "trans": trans, "vtm": vtm, "tasm": tasm, "munis": munis,
        "tramos": su["tramos"], "fuentes": fuentes, "fuentes_orden": orden_f,
    }


def json_para_script(obj) -> str:
    s = json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
    return s.replace("</", "<\\/").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")


def pagina(titulo, descripcion, contenido, raiz, scripts="", actualizado="—", head_extra="", titulo_completo=None):
    cfg = cargar_json(WEB / "plantilla" / "config.json")
    lic = registro_fuentes()["licencias"]
    citas = " · ".join(f"{html.escape(l['cita'])}" for l in lic.values()) + "."
    base = (WEB / "plantilla" / "base.html").read_text(encoding="utf-8")
    reemplazos = {
        "{{CSS}}": (WEB / "plantilla" / "estilos.css").read_text(encoding="utf-8"),
        "{{JS_COMUN}}": (WEB / "plantilla" / "comun.js").read_text(encoding="utf-8"),
        "{{TITULO_COMPLETO}}": html.escape(titulo_completo or f"{titulo} · {cfg['nombre_sitio']}"),
        "{{HEAD_EXTRA}}": head_extra,
        "{{TITULO}}": html.escape(titulo), "{{DESCRIPCION}}": html.escape(descripcion),
        "{{NOMBRE_SITIO}}": html.escape(cfg["nombre_sitio"]), "{{LEMA}}": html.escape(cfg["lema"]),
        "{{ANUNCIOS_ACTIVOS}}": "true" if cfg["anuncios_activos"] else "false",
        "{{BANNER_COOKIES_ACTIVO}}": "true" if cfg["banner_cookies_activo"] else "false",
        "{{CITAS}}": citas, "{{ACTUALIZADO}}": actualizado,
        "{{GENERADO}}": dt.date.today().strftime("%d/%m/%Y"),
        "{{SCRIPTS}}": scripts,
    }
    out = base.replace("{{CONTENIDO}}", contenido)
    for k, v in reemplazos.items():
        out = out.replace(k, v)
    out = out.replace("{{RAIZ}}", raiz)
    if "{{" in out:
        raise SystemExit(f"Plantilla con huecos sin rellenar en «{titulo}»")
    return out


def fecha_es(iso):
    if not iso:
        return "—"
    a, m, d = iso[:10].split("-")
    return f"{d}/{m}/{a}"


def construir_comparador():
    datos = datos_comparador()
    carpeta = WEB / "herramientas" / "comparador-vivienda"
    contenido = (carpeta / "contenido.html").read_text(encoding="utf-8")
    scripts = (
        "<script>window.DATOS=" + json_para_script(datos) + ";</script>\n"
        "<script>\n" + (carpeta / "calculo.js").read_text(encoding="utf-8") + "\n</script>\n"
        "<script>\n" + (carpeta / "app.js").read_text(encoding="utf-8") + "\n</script>"
    )
    act = max(f["act"] for f in datos["fuentes"].values() if f["act"] and f["organismo"].startswith("Ministerio"))
    out = pagina("Precio del m² de vivienda y suelo urbano por provincia y municipio",
                 "Compara el valor tasado medio de la vivienda y el precio del suelo urbano por m² en tu provincia o municipio con otras zonas, con datos oficiales del Ministerio de Vivienda.",
                 contenido, "../../", scripts, fecha_es(act))
    destino = SITIO / "vivienda" / "comparador-precio-m2" / "index.html"
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(out, encoding="utf-8")
    return destino, datos


def construir_portada(fabrica: list[dict]):
    por_cat = {c: [] for c in CATEGORIAS}
    for f in fabrica:
        por_cat[f["categoria"]].append(f)

    def tarjetas(cat):
        fs = sorted(por_cat[cat], key=lambda f: f["titulo"])
        if not fs:
            return ""
        items = "".join(f'<li><a href="{html.escape(f["_href"])}">{html.escape(f["titulo"])}</a></li>' for f in fs)
        return f'<h3 class="peq">Análisis por zona ({len(fs)})</h3><ul class="lista-analisis">{items}</ul>'

    pronto = {
        "pensiones": "Próximamente. Solo se publicarán herramientas con fórmulas verificadas en el BOE y la Seguridad Social.",
        "impuestos": "Próximamente. Solo se publicarán herramientas con fórmulas verificadas en el BOE y la AEAT, indicando su vigencia.",
    }
    secciones = f"""
<section class="seccion" id="vivienda"><h2>Vivienda</h2>
  <div class="tarjetas-herr">
    <a class="tarjeta tarjeta-herr" href="vivienda/comparador-precio-m2/index.html">
      <h3>Precio del m² en tu zona</h3>
      <p class="peq">Valor tasado de la vivienda y precio del suelo urbano por provincia y municipio, comparados y con su evolución trimestral.</p>
    </a>
  </div>
  {tarjetas("vivienda")}
</section>"""
    cal = sorted(por_cat["calculadoras"], key=lambda f: f["titulo"])
    items_cal = "".join(f'<a class="tarjeta tarjeta-herr" href="{html.escape(f["_href"])}"><h3>{html.escape(f["titulo"])}</h3></a>' for f in cal)
    secciones += (f'\n<section class="seccion" id="calculadoras"><h2>Calculadoras</h2>'
                  + (f'<div class="tarjetas-herr">{items_cal}</div>' if cal else '<p class="peq pronto">Próximamente.</p>')
                  + '<p><a href="calculadoras/index.html">Ver todas las calculadoras</a></p></section>')
    for cat in ("pensiones", "impuestos"):
        cuerpo = tarjetas(cat) or f'<p class="peq pronto">{pronto[cat]}</p>'
        secciones += f'\n<section class="seccion" id="{cat}"><h2>{CATEGORIAS[cat]}</h2>{cuerpo}</section>'
    contenido = """
<div class="cabeza-pagina">
  <h1>Herramientas claras con datos oficiales</h1>
  <p class="entradilla">Calculadoras y comparadores sobre vivienda, pensiones e impuestos en España. Cada cifra indica su fuente oficial y su fecha.</p>
</div>""" + secciones
    (SITIO / "index.html").write_text(pagina("Inicio", "Herramientas con datos oficiales sobre vivienda, pensiones e impuestos en España.", contenido, ""), encoding="utf-8")


def construir_fuentes():
    reg = registro_fuentes()
    man = cargar_json(DATA / "raw" / "manifest.json")
    bloques = []
    for lid, l in reg["licencias"].items():
        items = "".join(f"<li>{html.escape(x)}</li>" for x in l["resumen"])
        bloques.append(f"""<div class="tarjeta seccion"><h2>{html.escape(l['titular'])}</h2>
<p class="peq">{html.escape(l['marco'])} <a href="{html.escape(l['url'])}" rel="noopener noreferrer">Texto completo de las condiciones</a> (consultado el {fecha_es(l['consultado'])}).</p>
<ul>{items}</ul><p>Cita que usamos: <em>{html.escape(l['cita'])}</em>.</p></div>""")
    filas = []
    for f in reg["fuentes"]:
        m = man.get(f["fichero"], {})
        filas.append(f"<tr><td>{html.escape(f['organismo'])}</td><td>{html.escape(f['operacion'])}<div class='ayuda'>{html.escape(f['tabla'])}</div></td>"
                     f"<td><a href=\"{html.escape(f['url'])}\" rel=\"noopener noreferrer\">fichero</a></td><td>{fecha_es(m.get('last_modified'))}</td><td>{fecha_es(m.get('fecha_descarga'))}</td></tr>")
    contenido = f"""
<div class="cabeza-pagina"><h1>Fuentes y condiciones de reutilización</h1>
<p class="entradilla">Solo usamos datos de organismos públicos. Esta web no está vinculada a ellos ni cuenta con su patrocinio o aprobación.</p></div>
<section class="tarjeta"><h2>Ficheros utilizados</h2><div class="tabla-scroll"><table>
<thead><tr><th>Organismo</th><th>Operación y tabla</th><th>Enlace</th><th>Actualizado por la fuente</th><th>Descargado</th></tr></thead>
<tbody>{''.join(filas)}</tbody></table></div>
<p class="ayuda">«Actualizado por la fuente» es la fecha de última modificación que devuelve el servidor oficial al descargar el fichero.</p></section>
{''.join(bloques)}
<section class="tarjeta seccion"><h2>Privacidad</h2><p>Sin cookies, sin analítica y sin peticiones a otros servidores. Solo se guarda en tu navegador (localStorage) tu preferencia de tema claro u oscuro.</p></section>
"""
    (SITIO / "fuentes-y-licencias.html").write_text(pagina("Fuentes y licencias", "Fuentes oficiales y condiciones de reutilización de los datos.", contenido, ""), encoding="utf-8")


def dato(v) -> str:
    return html.escape(v.strip()) if isinstance(v, str) and v.strip() else PENDIENTE


def construir_legal():
    cfg = config_sitio()
    t = cfg.get("titular", {})
    email = t.get("email", "").strip()
    email_html = f'<a href="mailto:{html.escape(email)}">{html.escape(email)}</a>' if email else PENDIENTE
    nombre_sitio = html.escape(cfg["nombre_sitio"])
    # NIF y domicilio: obligatorios si la web tiene actividad económica (anuncios); si no, solo se muestran si existen
    filas_titular = f"<li>Nombre: {dato(t.get('nombre'))}</li>"
    for campo, etiqueta in (("nif", "NIF"), ("domicilio", "Domicilio")):
        if str(t.get(campo, "")).strip() or cfg.get("anuncios_activos"):
            filas_titular += f"<li>{etiqueta}: {dato(t.get(campo))}</li>"
    aviso = f"""
<div class="cabeza-pagina"><h1>Aviso legal</h1>
<p class="entradilla">Información general exigida por el artículo 10 de la Ley 34/2002, de servicios de la sociedad de la información y de comercio electrónico (LSSI).</p></div>
<section class="tarjeta seccion"><h2>Titular de la web</h2>
<ul>{filas_titular}<li>Correo electrónico: {email_html}</li></ul></section>
<section class="tarjeta seccion"><h2>Qué es {nombre_sitio}</h2>
<p>Una web informativa con herramientas y análisis elaborados a partir de datos públicos oficiales. Las cifras y estimaciones son <strong>una referencia orientativa</strong>: no son una tasación, ni asesoramiento financiero, fiscal o jurídico, y no sustituyen a la información de los organismos oficiales ni a la de un profesional.</p></section>
<section class="tarjeta seccion"><h2>Origen de los datos</h2>
<p>Los datos proceden de organismos públicos y se reutilizan conforme a sus condiciones (Ley 37/2007, sobre reutilización de la información del sector público). Cada página indica su fuente, su enlace y su fecha. Esta web no está vinculada a esos organismos ni cuenta con su patrocinio o aprobación. Detalle en <a href="fuentes-y-licencias.html">Fuentes y licencias</a>.</p></section>
<section class="tarjeta seccion"><h2>Enlaces</h2>
<p>Los enlaces a webs oficiales se ofrecen para consultar la fuente original. {nombre_sitio} no controla su contenido.</p></section>
<section class="tarjeta seccion"><h2>Errores</h2>
<p>Si encuentras un dato incorrecto, escríbenos a {email_html} indicando la página y lo corregiremos.</p></section>
"""
    privacidad = f"""
<div class="cabeza-pagina"><h1>Privacidad y cookies</h1>
<p class="entradilla">Esta web no usa cookies, no tiene analítica y no tiene formularios.</p></div>
<section class="tarjeta seccion"><h2>Responsable</h2>
<p>{dato(t.get("nombre"))} · {email_html}</p></section>
<section class="tarjeta seccion"><h2>Qué datos se tratan</h2>
<ul>
<li><strong>Cookies:</strong> ninguna, ni propias ni de terceros.</li>
<li><strong>Analítica:</strong> ninguna.</li>
<li><strong>En tu navegador:</strong> solo se guarda tu preferencia de tema claro u oscuro (localStorage). No sale de tu dispositivo y puedes borrarla desde tu navegador.</li>
<li><strong>Alojamiento:</strong> el proveedor que sirve la web puede registrar datos técnicos de conexión (como la dirección IP) para entregar las páginas y por seguridad.</li>
<li><strong>Correo:</strong> si nos escribes, usaremos tu dirección solo para responderte.</li>
</ul></section>
<section class="tarjeta seccion"><h2>Tus derechos</h2>
<p>Puedes ejercer tus derechos de acceso, rectificación, supresión, oposición, limitación y portabilidad escribiendo a {email_html}. También puedes reclamar ante la Agencia Española de Protección de Datos (<a href="https://www.aepd.es" rel="noopener noreferrer">www.aepd.es</a>).</p></section>
"""
    (SITIO / "aviso-legal.html").write_text(pagina("Aviso legal", "Titular de la web, condiciones de uso y origen de los datos.", aviso, ""), encoding="utf-8")
    (SITIO / "privacidad.html").write_text(pagina("Privacidad y cookies", "Esta web no usa cookies ni analítica.", privacidad, ""), encoding="utf-8")


def construir_404():
    contenido = """
<div class="cabeza-pagina"><h1>Página no encontrada</h1>
<p class="entradilla">La dirección no existe o ha cambiado.</p></div>
<p><a href="/index.html">Ir al inicio</a> · <a href="/vivienda/comparador-precio-m2/index.html">Comparador del precio del m²</a></p>
"""
    # Se sirve en cualquier ruta: los enlaces de la plantilla van desde la raíz del dominio
    (SITIO / "404.html").write_text(pagina("Página no encontrada", "Página no encontrada.", contenido, "/"), encoding="utf-8")


ENLACES_LEGALES = 'Fuentes y licencias</a> · <a href="{r}aviso-legal.html">Aviso legal</a> · <a href="{r}privacidad.html">Privacidad</a></p>'


def incorporar_fabrica(fabrica: list[dict]):
    """Copia cada página aprobada a su ruta en sitio/ (las generadas antes de existir el aviso legal reciben su enlace)
    y añade el bloque de 3 a 5 páginas relacionadas (solo enlaza páginas que están en el sitio)."""
    rel = relacionadas(fabrica)
    nombres = nombres_cortos(fabrica)
    for f in fabrica:
        destino = RAIZ / f["ruta_publicacion"]
        destino.parent.mkdir(parents=True, exist_ok=True)
        texto = f["_origen"].read_text(encoding="utf-8")
        if "aviso-legal.html" not in texto:
            r = "../" * (len(Path(f["ruta_publicacion"]).parts) - 2)
            texto = texto.replace("Fuentes y licencias</a></p>", ENLACES_LEGALES.format(r=r), 1)
        if "calculadoras/index.html" not in texto:  # las páginas empaquetadas antes de existir la sección reciben su enlace
            texto = re.sub(r'(<a href="((?:\.\./)*)vivienda/index.html">Vivienda</a>)',
                           lambda m: m.group(1) + f'\n      <a href="{m.group(2)}calculadoras/index.html">Calculadoras</a>', texto, count=1)
        if f.get("categoria") == "calculadoras" and 'class="seccion relacionadas"' not in texto:
            texto = texto.replace('<section class="seccion" aria-labelledby="t-fuentes">',
                                  bloque_relacionadas_calculadoras(f["slug"], fabrica) + '<section class="seccion" aria-labelledby="t-fuentes">', 1)
        elif rel.get(f["slug"]) and 'class="seccion relacionadas"' not in texto:
            texto = texto.replace('<section class="seccion" aria-labelledby="t-fuentes">',
                                  bloque_relacionadas(rel[f["slug"]], nombres) + '<section class="seccion" aria-labelledby="t-fuentes">', 1)
        destino.write_text(texto, encoding="utf-8")


# ------------------------------------------------------------------ SEO y navegación del sitio
def _cat():
    sys.path.insert(0, str(RAIZ / "fabrica" / "lib"))
    from catalogo import catalogo, nombre_para_slug
    return catalogo(), nombre_para_slug


def relacionadas(fabrica: list[dict]) -> dict[str, list[tuple[str, str]]]:
    """3 a 5 páginas relacionadas por página: su provincia y los municipios más poblados de la misma provincia
    (o, en una provincia, sus municipios más poblados). Solo enlaza páginas que están en el sitio."""
    temas, _ = _cat()
    por_slug = {f["slug"]: f for f in fabrica}
    t_por_slug = {t["slug"]: t for t in temas.values() if t["slug"] in por_slug and t["categoria"] == "vivienda"}
    prov_pag = {t["zona"]: t["slug"] for t in t_por_slug.values() if t["tipo"] == "vivienda_provincia"}
    zonas = {z["id"]: z for z in cargar_json(DATA / "territorio.json")["zonas"]}
    ccaa_pag = {t["zona"]: t["slug"] for t in t_por_slug.values() if t["tipo"] == "vivienda_ccaa"}
    munis = {}
    for t in t_por_slug.values():
        if t["tipo"] == "vivienda_municipio":
            munis.setdefault(t["provincia"], []).append(t)
    for l in munis.values():
        l.sort(key=lambda t: -(t.get("poblacion") or 0))
    out = {}
    for slug, t in t_por_slug.items():
        rel = []
        if t["tipo"] == "vivienda_ccaa":  # sus provincias, y después otras comunidades
            rel = [prov_pag[f"P{c}"] for c in zonas[t["zona"]].get("provincias", []) if f"P{c}" in prov_pag][:5]
            rel += [s for s in sorted(ccaa_pag.values()) if s != slug and s not in rel][:3 - len(rel)]
            out[slug] = [(s, por_slug[s]["titulo"]) for s in rel[:5]]
            continue
        prov = t.get("provincia") if t["tipo"] == "vivienda_municipio" else t["zona"]
        ca = zonas.get(prov, {}).get("ccaa")
        if t["tipo"] == "vivienda_provincia" and ca in ccaa_pag:
            rel.append(ccaa_pag[ca])
        if t["tipo"] == "vivienda_municipio" and prov in prov_pag:
            rel.append(prov_pag[prov])
        rel += [m["slug"] for m in munis.get(prov, []) if m["slug"] != slug][:5 - len(rel)]
        if len(rel) < 3:  # provincia con pocos municipios con dato: completar con provincias
            rel += [s for s in sorted(prov_pag.values()) if s not in rel and s != slug][:3 - len(rel)]
        out[slug] = [(s, por_slug[s]["titulo"]) for s in rel[:5]]
    return out


def bloque_relacionadas(lista, nombres) -> str:
    li = "".join(f'<li><a href="../{s}/index.html">{html.escape(nombres.get(s, s))}</a></li>' for s, _ in lista)
    return ('<section class="seccion relacionadas" aria-labelledby="t-rel"><h2 id="t-rel">Páginas relacionadas</h2>'
            f'<div class="tarjeta"><ul>{li}</ul></div></section>\n')


def nombres_cortos(fabrica: list[dict]) -> dict[str, str]:
    temas, nps = _cat()
    out = {}
    for t in temas.values():
        if t["tipo"] == "vivienda_municipio":
            out[t["slug"]] = f"Precio de la vivienda en {nps(t['nombre_zona'])}"
        elif t["tipo"] == "vivienda_provincia":
            out[t["slug"]] = f"Vivienda y suelo en la provincia de {nps(t['nombre_zona'])}"
        elif t["tipo"] == "vivienda_ccaa":
            out[t["slug"]] = f"Precio de la vivienda en {t['nombre_zona']} (comunidad)"
    return out


def bloque_relacionadas_calculadoras(slug: str, fabrica: list[dict]) -> str:
    """3 a 5 enlaces: otras calculadoras publicadas (hasta 3), el comparador de precio por m² y el índice de calculadoras."""
    hermanas = sorted((f for f in fabrica if f.get("categoria") == "calculadoras" and f["slug"] != slug), key=lambda f: f["titulo"])[:3]
    enlaces = [(f"../{f['slug']}/index.html", f["titulo"]) for f in hermanas]
    enlaces.append(("../../vivienda/comparador-precio-m2/index.html", "Comparador del precio del m² por provincia y municipio"))
    enlaces.append(("../index.html", "Todas las calculadoras de Cifra Útil"))
    if len(enlaces) < 3:
        enlaces.append(("../../como-calculamos.html", "Cómo calculamos: metodología y fuentes"))
    li = "".join(f'<li><a href="{html.escape(h)}">{html.escape(n)}</a></li>' for h, n in enlaces[:5])
    return ('<section class="seccion relacionadas" aria-labelledby="t-rel"><h2 id="t-rel">Páginas relacionadas</h2>'
            f'<div class="tarjeta"><ul>{li}</ul></div></section>\n')


def construir_indice_calculadoras(fabrica: list[dict]):
    """Índice /calculadoras/: las calculadoras que ya están en la web."""
    cal = sorted((f for f in fabrica if f.get("categoria") == "calculadoras"), key=lambda f: f["titulo"])
    items = "".join(f'<a class="tarjeta tarjeta-herr" href="{html.escape(f["slug"])}/index.html"><h3>{html.escape(f["titulo"])}</h3></a>' for f in cal)
    cuerpo = (f'<div class="tarjetas-herr">{items}</div>' if cal else
              '<p class="peq pronto">Próximamente: todavía no hay calculadoras publicadas.</p>')
    contenido = ('<div class="cabeza-pagina"><div class="migas"><a href="../index.html">Inicio</a> › Calculadoras</div>'
                 '<h1>Calculadoras útiles: hipoteca, inversión, coche, gimnasio y vivienda</h1>'
                 '<p class="entradilla">Calculadoras que funcionan en tu navegador, sin registro ni cookies. Cada una explica su fórmula, '
                 'cita su fuente y se comprueba con casos de prueba antes de publicarse.</p></div>'
                 f'<section class="seccion">{cuerpo}</section>')
    titulo = "Calculadoras útiles: hipoteca, interés compuesto y más"
    desc = ("Calculadoras gratuitas con fórmula y fuente explicadas: cuota de hipoteca, interés compuesto, sueldo para un coche, "
            "repetición máxima en el gimnasio y precio de una vivienda por zona.")
    (SITIO / "calculadoras").mkdir(parents=True, exist_ok=True)
    (SITIO / "calculadoras" / "index.html").write_text(pagina(titulo, desc[:160], contenido, "../", titulo_completo=titulo), encoding="utf-8")


def construir_indice_vivienda(fabrica: list[dict]):
    """Índice de la categoría: todas las páginas de vivienda agrupadas por provincia."""
    temas, nps = _cat()
    zonas = {z["id"]: z for z in cargar_json(DATA / "territorio.json")["zonas"]}
    por_slug = {t["slug"]: t for t in temas.values()}
    grupos, comunidades = {}, []
    for f in fabrica:
        t = por_slug.get(f["slug"])
        if not t or f.get("categoria") != "vivienda":
            continue
        if t["tipo"] == "vivienda_ccaa":
            comunidades.append(t)
            continue
        prov = t.get("provincia") if t["tipo"] == "vivienda_municipio" else t["zona"]
        grupos.setdefault(prov, []).append(t)
    secciones = []
    for prov in sorted(grupos, key=lambda z: nps(zonas[z]["nombre"])):
        ts = sorted(grupos[prov], key=lambda t: (t["tipo"] != "vivienda_provincia", nps(t["nombre_zona"])))
        li = "".join(f'<li><a href="{t["slug"]}/index.html">'
                     + (f"Provincia de {html.escape(nps(t['nombre_zona']))}" if t["tipo"] == "vivienda_provincia"
                        else html.escape(nps(t["nombre_zona"]))) + "</a></li>" for t in ts)
        secciones.append(f'<section class="seccion"><h2>{html.escape(nps(zonas[prov]["nombre"]))}</h2>'
                         f'<div class="tarjeta"><ul class="lista-analisis">{li}</ul></div></section>')
    if comunidades:
        li = "".join(f'<li><a href="{t["slug"]}/index.html">{html.escape(t["nombre_zona"])}</a></li>'
                     for t in sorted(comunidades, key=lambda t: nps(t["nombre_zona"])))
        secciones.insert(0, '<section class="seccion"><h2>Comunidades autónomas</h2>'
                            f'<div class="tarjeta"><ul class="lista-analisis">{li}</ul></div></section>')
    calc_viv = [f for f in fabrica if f.get("categoria") == "calculadoras" and f["slug"] in
                ("calculadora-hipoteca-cuota-mensual", "calculadora-precio-vivienda-comunidad-provincia-municipio")]
    if calc_viv:
        li = "".join(f'<li><a href="../{html.escape(f["_href"])}">{html.escape(f["titulo"])}</a></li>' for f in sorted(calc_viv, key=lambda f: f["titulo"]))
        secciones.insert(0, '<section class="seccion"><h2>Calculadoras de vivienda</h2>'
                            f'<div class="tarjeta"><ul class="lista-analisis">{li}</ul></div></section>')
    n = sum(len(v) for v in grupos.values()) + len(comunidades)
    contenido = ('<div class="cabeza-pagina"><div class="migas"><a href="../index.html">Inicio</a> › Vivienda</div>'
                 f'<h1>Precio de la vivienda por municipio y provincia</h1><p class="entradilla">{n} páginas con el valor '
                 'tasado de la vivienda y el precio del suelo urbano, con datos oficiales del Ministerio de Vivienda y Agenda '
                 'Urbana. También puedes usar el <a href="comparador-precio-m2/index.html">comparador de precio por m²</a>.</p></div>'
                 + "".join(secciones))
    titulo = "Precio de la vivienda por municipio y provincia en España"
    desc = (f"Índice de {n} páginas con el precio de la vivienda (valor tasado por m²) y del suelo urbano en municipios "
            "y provincias de España, con datos oficiales del Ministerio de Vivienda.")
    (SITIO / "vivienda").mkdir(parents=True, exist_ok=True)
    (SITIO / "vivienda" / "index.html").write_text(pagina(titulo, desc[:160], contenido, "../",
                                                          titulo_completo=titulo), encoding="utf-8")


def construir_como_calculamos():
    contenido = """
<div class="cabeza-pagina"><div class="migas"><a href="index.html">Inicio</a> › Cómo calculamos</div>
<h1>Cómo calculamos</h1>
<p class="entradilla">Metodología, fuentes y controles de las cifras de esta web.</p></div>
<section class="tarjeta seccion"><h2>Origen de los datos</h2>
<p>Todas las cifras proceden de organismos públicos: Ministerio de Vivienda y Agenda Urbana (Estadística de Valor Tasado de Vivienda y Estadística de Precios de Suelo Urbano) e Instituto Nacional de Estadística (padrón municipal). Cada página enlaza el fichero oficial exacto, la página de la estadística y la fecha en que la fuente lo actualizó. Detalle en <a href="fuentes-y-licencias.html">Fuentes y licencias</a>.</p></section>
<section class="tarjeta seccion"><h2>Qué significa cada cifra</h2>
<ul>
<li><strong>Valor tasado medio</strong>: media de las tasaciones de vivienda libre realizadas en el trimestre, en euros por metro cuadrado construido. No es el precio de venta de una vivienda concreta.</li>
<li><strong>Precio del suelo urbano</strong>: precio medio por metro cuadrado de las compraventas de suelo urbano. Solo se publica por provincia y por tamaño de municipio, no por municipio.</li>
<li><strong>Variaciones</strong>: (valor ÷ valor de referencia − 1) × 100, con las cifras publicadas, redondeadas al decimal.</li>
<li><strong>Puestos y comparaciones</strong>: se ordenan las zonas con dato en el mismo trimestre.</li>
</ul></section>
<section class="tarjeta seccion"><h2>Controles antes de publicar</h2>
<p>Cada página pasa un control automático antes de publicarse: fuente oficial enlazada, fecha de vigencia visible, todas las cifras del texto iguales a las oficiales, texto propio y distinto de las demás páginas, sin duplicados, nota de método y metadatos correctos. Si algo falla, la página no se publica; si algo es dudoso, la revisa una persona.</p></section>
<section class="tarjeta seccion"><h2>Límites</h2>
<p>Son medias oficiales de toda una zona. Una vivienda concreta puede valer bastante más o menos según su estado, planta, calidades o calle. No es una tasación ni asesoramiento financiero, fiscal o jurídico.</p></section>
"""
    titulo = "Cómo calculamos: metodología y fuentes oficiales de Cifra Útil"
    desc = ("Metodología de Cifra Útil: de dónde salen las cifras de vivienda, qué significa el valor tasado y el precio "
            "del suelo, cómo se calculan las variaciones y qué controles pasa cada página.")
    (SITIO / "como-calculamos.html").write_text(pagina(titulo, desc, contenido, "", titulo_completo=titulo), encoding="utf-8")


def seo_generico(p: Path, base: str, u: str):
    """Canonical, Open Graph y BreadcrumbList para las páginas que no traen los suyos (portada, legales...)."""
    texto = p.read_text(encoding="utf-8")
    if 'property="og:title"' in texto:
        return
    sys.path.insert(0, str(RAIZ / "fabrica" / "lib"))
    import re as _re
    import seo
    tit = html.unescape(_re.search(r"<title>([^<]*)</title>", texto).group(1))
    m = _re.search(r'<meta name="description" content="([^"]*)"', texto)
    desc = html.unescape(m.group(1)) if m else tit
    h1 = _re.search(r"<h1[^>]*>(.*?)</h1>", texto, _re.S)
    nombre = html.unescape(_re.sub(r"<[^>]+>", "", h1.group(1))).strip() if h1 else tit
    migas = [("Inicio", base + "/")] + ([] if u == base + "/" else [(nombre, u)])
    tipo = "herramienta" if "comparador" in u else "pagina"
    cab = seo.cabecera(u, tit, desc, migas, tipo)
    texto = _re.sub(r'<link rel="canonical"[^>]*>\n?', "", texto)
    texto = texto.replace('<meta name="color-scheme"', cab + '<meta name="color-scheme"', 1)
    p.write_text(texto, encoding="utf-8")


def url_publica(base: str, rel: str) -> str:
    rel = rel.replace("\\", "/")
    if rel == "index.html":
        return base + "/"
    if rel.endswith("/index.html"):
        return base + "/" + rel[: -len("index.html")]
    return base + "/" + rel


def construir_indexacion():
    """robots.txt, _headers y, si hay url_base, sitemap.xml y <link rel=canonical> en cada página."""
    base = config_sitio().get("url_base", "").strip().rstrip("/")
    paginas = sorted(p for p in SITIO.rglob("*.html") if p.name != "404.html")
    robots = "User-agent: *\nAllow: /\n"
    if base:
        hoy = dt.date.today().isoformat()
        urls = []
        for p in paginas:
            u = url_publica(base, p.relative_to(SITIO).as_posix())
            urls.append(f"  <url><loc>{html.escape(u)}</loc><lastmod>{hoy}</lastmod></url>")
            seo_generico(p, base, u)
            texto = p.read_text(encoding="utf-8")
            if 'rel="canonical"' not in texto:
                texto = texto.replace('<meta name="color-scheme"', f'<link rel="canonical" href="{html.escape(u)}">\n<meta name="color-scheme"', 1)
                p.write_text(texto, encoding="utf-8")
        (SITIO / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n'
                                           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                           + "\n".join(urls) + "\n</urlset>\n", encoding="utf-8")
        robots += f"Sitemap: {base}/sitemap.xml\n"
    (SITIO / "robots.txt").write_text(robots, encoding="utf-8")
    (SITIO / "_headers").write_text("/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: no-referrer\n"
                                    "  X-Frame-Options: DENY\n  Permissions-Policy: camera=(), microphone=(), geolocation=()\n",
                                    encoding="utf-8")


def main() -> int:
    if SITIO.exists():
        shutil.rmtree(SITIO)
    SITIO.mkdir()
    fabrica = paginas_fabrica()
    destino, datos = construir_comparador()
    construir_portada(fabrica)
    construir_fuentes()
    construir_legal()
    construir_404()
    incorporar_fabrica(fabrica)
    construir_indice_vivienda(fabrica)
    construir_indice_calculadoras(fabrica)
    construir_como_calculamos()
    construir_indexacion()
    for p in sorted(SITIO.rglob("*.html")):
        print(f"[OK] {p.relative_to(RAIZ)}  {p.stat().st_size / 1024:.0f} KB")
    print(f"Páginas de la fábrica incorporadas: {len(fabrica)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
