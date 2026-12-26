#!/usr/bin/env python3
"""Estación 5 · Construcción.

Genera la página de cada pieza desde la plantilla común + plantilla de tipo, con TEXTO PROPIO.
El texto lo redacta una IA (u otra persona) en fabrica/redaccion/<slug>.md; este script nunca
redacta ni rellena con frases-plantilla. Si falta el texto (o se escribió con datos de otro
trimestre), deja un ENCARGO en encargos/<slug>.md con los datos permitidos y marca la pieza
como «esperando_redaccion». Al volver a ejecutar la fábrica, la pieza continúa.

Topes de IA: un encargo = una tarea de IA. Antes de crear uno NUEVO se comprueban los topes de config.json
(«ia»: tope_dia y tope_semana; semana = últimos 7 días naturales incluyendo hoy). Si se alcanzan, NO se crea el
encargo: la pieza queda esperando y se anota un aviso «pausa_tope». Reescribir un encargo ya contado no gasta tope.

Piezas devueltas por ti (rechazar / pedir cambios): el encargo incluye LITERALMENTE tus comentarios, y un texto
que ya devolviste (misma huella sha256) no se vuelve a usar: hay que redactarlo de nuevo.

Salida: trabajo/<lote>/<pieza>/index.html y texto.txt
"""
import hashlib
import html
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "lib"))
import vivienda as V  # noqa: E402
from catalogo import catalogo, nombre_para_slug  # noqa: E402
import seo  # noqa: E402
import calculadoras as calc  # noqa: E402
import idiomas  # noqa: E402
import vivienda_intl as VI  # noqa: E402
import pagina_intl as PI  # noqa: E402
from fabrica_comun import FABRICA, activas, arrancar, escribir_json, fmt_num, leer_json  # noqa: E402

import construir  # noqa: E402  (scripts/construir.py: plantilla común del sitio)

CAMPOS_OBLIGATORIOS = ("tema", "titulo", "descripcion", "entradilla", "periodo_datos", "redactado_por", "fecha")


# ---------------------------------------------------------------- redacción
def leer_redaccion(ruta: Path):
    t = ruta.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", t, re.S)
    if not m:
        raise ValueError("falta la cabecera --- ... ---")
    meta = {}
    for linea in m.group(1).splitlines():
        if ":" in linea:
            k, v = linea.split(":", 1)
            meta[k.strip()] = v.strip()
    faltan = [c for c in CAMPOS_OBLIGATORIOS if not meta.get(c)]
    if faltan:
        raise ValueError("faltan campos en la cabecera: " + ", ".join(faltan))
    return meta, m.group(2).strip()


def tabla_md(filas: list) -> str:
    """Tabla de Markdown (cabecera, línea de guiones y filas). Sin línea de guiones no es una tabla: párrafo normal."""
    celdas = [[c.strip() for c in re.split(r"(?<!\\)\|", f.strip().strip("|"))] for f in filas]
    if len(celdas) < 3 or not all(re.fullmatch(r":?-{2,}:?", c) for c in celdas[1]):
        return f"<p>{inline(' '.join(filas))}</p>"
    n = len(celdas[0])

    def fila(cs, et):
        return "<tr>" + "".join(f"<{et}>{inline(c)}</{et}>" for c in (cs + [""] * n)[:max(n, len(cs))]) + "</tr>"
    return ('<div class="tabla-scroll"><table><thead>' + fila(celdas[0], "th") + "</thead><tbody>"
            + "".join(fila(c, "td") for c in celdas[2:]) + "</tbody></table></div>")


def md_a_html(md: str) -> str:
    """Subtítulos, listas, tablas y párrafos. Lo pegado a un subtítulo (sin línea en blanco) no se pierde."""
    out = []
    for bloque in re.split(r"\n\s*\n", md.strip()):
        tipo, lineas = None, []

        def cerrar():
            if tipo == "p":
                out.append(f"<p>{inline(' '.join(lineas))}</p>")
            elif tipo == "ul":
                out.append("<ul>" + "".join(f"<li>{inline(x)}</li>" for x in lineas) + "</ul>")
            elif tipo == "ol":
                inicio = f' start="{lineas[0][0]}"' if lineas[0][0] != 1 else ""
                out.append(f"<ol{inicio}>" + "".join(f"<li>{inline(x)}</li>" for _, x in lineas) + "</ol>")
            elif tipo == "tabla":
                out.append(tabla_md(lineas))

        for linea in (x.strip() for x in bloque.strip().splitlines()):
            if not linea:
                continue
            sub = re.match(r"#{2,4} +(.+)", linea)
            num = re.match(r"(\d{1,2})[.)] +(.+)", linea)
            if sub:
                cerrar()
                tipo, lineas = None, []
                out.append(f"<h3>{inline(sub.group(1))}</h3>")
                continue
            if linea.startswith("- "):
                nuevo, valor = "ul", linea[2:]
            elif num and (tipo == "ol" or int(num.group(1)) == 1):
                nuevo, valor = "ol", (int(num.group(1)), num.group(2))
            elif linea.startswith("|"):
                nuevo, valor = "tabla", linea
            else:
                nuevo, valor = "p", linea
            if nuevo != tipo:
                cerrar()
                tipo, lineas = nuevo, []
            lineas.append(valor)
        cerrar()
    return "\n".join(out)


def inline(s: str) -> str:
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    return re.sub(r"(?<![\w*])\*([^*<>\s](?:[^*<>]*[^*<>\s])?)\*(?![\w*])", r"<em>\1</em>", s)


def texto_plano(md: str) -> str:
    # Quita marcas de Markdown (viñetas al inicio de línea, #, *) sin borrar el signo menos de las cifras
    md = re.sub(r"(?m)^\s*[-*]\s+", " ", md)
    return re.sub(r"[#*]+ ?", " ", md)


# ---------------------------------------------------------------- encargo
def escribir_encargo(esp, pieza, brief, ficha, cifras, motivo, comentarios=()):
    f = ficha
    claves = [
        ("Valor tasado medio (€/m² construido)", f["valor_tasado"]["valor"], 1),
        ("Media de España (€/m²)", f["espana"]["valor"], 1),
        ("Diferencia con España (%)", f["diferencia_espana_pct"]["valor"], 1),
        ("Variación trimestral (%)", f["var_trimestral"]["valor"], 1),
        ("Variación interanual (%)", f["var_anual"]["valor"], 1),
        ("Variación desde " + f["var_5_anos"]["desde"] + " (%)", f["var_5_anos"]["valor"], 1),
        ("Variación desde " + f["var_10_anos"]["desde"] + " (%)", f["var_10_anos"]["valor"], 1),
        ("Variación interanual de España (%)", f["espana_var_anual"]["valor"], 1),
    ]
    if f.get("posicion_ccaa"):
        claves.append((f"Puesto entre {f['posicion_ccaa']['de']} comunidades y ciudades autónomas", f["posicion_ccaa"]["valor"], 0))
        claves.append(("Municipios de más de 25.000 habitantes con dato en la comunidad", f["municipios_con_dato"]["valor"], 0))
        for pr in f["provincias_ccaa"]["lista"]:
            claves.append((f"Provincia de {pr['nombre']}: valor tasado (€/m²)", pr["valor"], 1))
            claves.append((f"Provincia de {pr['nombre']}: variación interanual (%)", pr["var_anual"], 1))
            claves.append((f"Provincia de {pr['nombre']}: puesto entre {f['provincias_ccaa']['de_provincias']} provincias", pr["posicion_provincias"], 0))
    if f.get("valor_provincia"):
        claves += [("Valor de su provincia (€/m²)", f["valor_provincia"]["valor"], 1),
                   ("Diferencia con su provincia (%)", f["diferencia_provincia_pct"]["valor"], 1),
                   ("Tasaciones en el trimestre", f["tasaciones"]["valor"], 0),
                   ("Población oficial a " + f["poblacion"]["periodo"], f["poblacion"]["valor"], 0)]
    for k in ("valor_hasta5", "valor_mas5"):
        if f.get(k):
            claves.append((("Vivienda de hasta 5 años" if k == "valor_hasta5" else "Vivienda de más de 5 años") + " (€/m²)", f[k]["valor"], 1))
    for k in ("suelo_total", "suelo_tramo"):
        s = f.get(k)
        if s:
            nz = "Ceuta y Melilla" if s["zona"] == "CEML" else V.cargar()["zonas"][s["zona"]]["nombre"]
            claves.append((f"Suelo urbano ({s['nombre_tramo'].lower()}) en {nz} (€/m², {s['periodo']})", s["valor"], 2))
            claves.append((f"Variación interanual de ese suelo (%)", s["var_anual"], 1))
    claves.append((f"Compraventas de suelo en el trimestre ({'comunidad' if f.get('es_ccaa') else 'provincia'})",
                   f["transacciones_suelo"]["valor"], 0))
    tabla = "\n".join(f"- {k}: {'sin dato' if v is None else fmt_num(v, d)}" for k, v, d in claves)
    bloque_user = ""
    if comentarios:
        bloque_user = ("\n## Comentarios del usuario sobre la versión anterior (INSTRUCCIONES OBLIGATORIAS)\n"
                       "El usuario devolvió esta página. Aplica sus comentarios, tal cual los escribió, en el texto nuevo:\n\n"
                       + "\n\n".join(f"### {c.get('fecha', '')} · {c.get('decision', '')}\n{c.get('comentario') or '(sin comentario)'}"
                                     for c in comentarios) + "\n")
    texto = f"""# Encargo de redacción · {pieza['slug']}

Motivo: {motivo}
{bloque_user}
Escribe el fichero `fabrica/redaccion/{pieza['slug']}.md` con esta cabecera y un texto propio en español.

```
---
tema: {pieza['tema']}
titulo: (titular único, máx. 70 caracteres, que no sea «Precio de la vivienda en X»)
descripcion: (meta descripción, máx. 155 caracteres)
entradilla: (una o dos frases)
periodo_datos: {brief['periodo']}
redactado_por: IA (indica el modelo) / persona
fecha: AAAA-MM-DD
---
```

## Reglas (las comprueba el control de calidad, que es bloqueante)
- Entre {esp.config['calidad']['min_palabras_texto']} y {esp.config['calidad']['max_palabras_texto']} palabras. Tono claro, útil para alguien que quiere comprar, vender o alquilar.
- SOLO puedes escribir cifras que estén en la lista de abajo (con el mismo redondeo o menos decimales),
  años o enteros pequeños (hasta {esp.config['calidad']['enteros_libres_hasta']}). Cualquier otro número rechaza la pieza.
- No atribuyas causas que los datos no muestran (nada de «por el turismo», «por los tipos de interés»...).
- No menciones portales inmobiliarios ni copies textos de otras webs.
- No repitas estructuras de otras páginas: el control rechaza textos parecidos (similitud > {esp.config['calidad']['max_similitud']}).
- El aviso «referencia orientativa, no es una tasación» y las fuentes ya los pone la plantilla.
- Puedes usar párrafos, subtítulos «### », listas «- » y **negritas**.

## Ángulo
{brief['angulo']}

## Dato único de esta página
""" + "\n".join(f"- {x}" for x in brief["dato_unico"]) + f"""

## Cifras disponibles ({f['nombre']}, {brief['periodo']})
{tabla}

Lista completa de valores citables (para referencia): {', '.join(fmt_num(c, 2) for c in cifras[:400])}
"""
    esp.encargos.mkdir(parents=True, exist_ok=True)
    (esp.encargos / f"{pieza['slug']}.md").write_text(texto, encoding="utf-8")


# ---------------------------------------------------------------- página
def euros(x, d=0):
    return "sin dato" if x is None else fmt_num(x, d)


def pct(x):
    return "—" if x is None else ("+" if x > 0 else "") + fmt_num(x, 1) + " %"


def periodo_txt(p):
    return calc.periodo_txt(p)


def fecha_es(iso):
    return construir.fecha_es(iso)


def tarjeta(titulo, cifra, unidad, lineas, fuente_txt):
    return f"""    <article class="tarjeta"><div class="etiqueta">{titulo}</div>
      <div class="cifra num">{cifra}<span class="ud">{unidad}</span></div>
      {''.join(f'<div class="peq" style="margin-top:.3rem">{l}</div>' for l in lineas)}
      <p class="dato-meta">{fuente_txt}</p></article>"""


def cita_fuente(fu, periodo):
    return (f'Fuente: <a href="{html.escape(fu["url_pagina"])}" rel="noopener noreferrer">{html.escape(fu["operacion"])}</a> '
            f'({html.escape(fu["organismo"])}). Dato de {periodo_txt(periodo)} · actualizado por la fuente el {fecha_es(fu["ultima_actualizacion_fuente"])}.')


def grafico_svg(serie, serie_es, nombre):
    pts = [(o["periodo"], o["valor"]) for o in serie]
    es = {o["periodo"]: o["valor"] for o in serie_es}
    periodos = [p for p, _ in pts]
    vals = [v for _, v in pts if v is not None] + [es[p] for p in periodos if es.get(p) is not None]
    W, H, ml, mr, mt, mb = 760, 300, 56, 150, 24, 28
    lo, hi = min(vals), max(vals)
    paso = 10 ** len(str(int(max(1, (hi - lo) / 5)))) / 10
    for f in (1, 2, 5, 10):
        if (hi - lo) / (paso * f) <= 6:
            paso *= f
            break
    y0, y1 = max(0, (lo // paso) * paso), (hi // paso + 1) * paso
    X = lambda k: ml + k * (W - ml - mr) / max(1, len(periodos) - 1)  # noqa: E731
    Y = lambda v: mt + (1 - (v - y0) / (y1 - y0)) * (H - mt - mb)  # noqa: E731
    s = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="Evolución del valor tasado en {html.escape(nombre)} y en España, euros por m²">']
    v = y0
    while v <= y1 + 1e-9:
        s.append(f'<line x1="{ml}" x2="{W-mr}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="var(--rejilla)"/>'
                 f'<text x="{ml-8}" y="{Y(v)+4:.1f}" text-anchor="end" font-size="11" fill="var(--texto-3)">{fmt_num(v)}</text>')
        v += paso
    s.append(f'<text x="{ml-8}" y="{mt-12}" text-anchor="end" font-size="11" fill="var(--texto-3)">€/m²</text>')
    for k, p in enumerate(periodos):
        if p.endswith("T1") and int(p[:4]) % 2 == 0:
            s.append(f'<text x="{X(k):.1f}" y="{H-8}" text-anchor="middle" font-size="11" fill="var(--texto-3)">{p[:4]}</text>')
    etiquetas = []
    for nom, color, getter in ((nombre, "var(--serie-1)", dict(pts).get), ("España", "var(--serie-2)", es.get)):
        d, abierto, ult = "", False, None
        for k, p in enumerate(periodos):
            val = getter(p)
            if val is None:
                abierto = False
                continue
            d += f"{'L' if abierto else 'M'}{X(k):.1f} {Y(val):.1f}"
            abierto, ult = True, (X(k), Y(val))
        s.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="2" stroke-linejoin="round"/>')
        if ult:
            s.append(f'<circle cx="{ult[0]:.1f}" cy="{ult[1]:.1f}" r="4" fill="{color}" stroke="var(--superficie)" stroke-width="2"/>')
            etiquetas.append([ult[1], nom])
    etiquetas.sort()
    if len(etiquetas) == 2 and etiquetas[1][0] - etiquetas[0][0] < 14:
        etiquetas[1][0] = etiquetas[0][0] + 14
    for y, nom in etiquetas:
        s.append(f'<text x="{W-mr+10}" y="{y+4:.1f}" font-size="11" font-weight="600" fill="var(--texto-2)">{html.escape(nom[:22])}</text>')
    s.append("</svg>")
    leyenda = (f'<div class="leyenda"><span><i style="background:var(--serie-1)"></i>{html.escape(nombre)}</span>'
               f'<span><i style="background:var(--serie-2)"></i>España</span></div>')
    return leyenda + '<div class="grafico">' + "".join(s) + "</div>"


def tabla_html(serie, serie_es):
    es = {o["periodo"]: o["valor"] for o in serie_es}
    filas = "".join(f'<tr><td>{periodo_txt(o["periodo"])}</td><td class="n">{euros(o["valor"], 1)}</td><td class="n">{euros(es.get(o["periodo"]), 1)}</td></tr>'
                    for o in reversed(serie[-12:]))
    return f"<table><thead><tr><th>Trimestre</th><th class='n'>Zona €/m²</th><th class='n'>España €/m²</th></tr></thead><tbody>{filas}</tbody></table>"


def calculadora_html(f):
    """Calculadora orientativa: superficie construida × valor tasado medio oficial de la zona (€/m²)."""
    p = f["periodo"]
    opciones = [("media", "Cualquier antigüedad (valor medio)", f["valor_tasado"]["valor"])]
    if (f.get("valor_hasta5") or {}).get("valor") is not None:
        opciones.append(("hasta5", "Vivienda de hasta 5 años", f["valor_hasta5"]["valor"]))
    if (f.get("valor_mas5") or {}).get("valor") is not None:
        opciones.append(("mas5", "Vivienda de más de 5 años", f["valor_mas5"]["valor"]))
    if opciones[0][2] is None:
        return ""
    nom = html.escape(f["nombre"])
    sel = "".join(f'<option value="{v}" data-etiqueta="{html.escape(t)}">{html.escape(t)} · {euros(v, 1)} €/m²</option>'
                  for _, t, v in opciones)
    campo_ant = (f'<label class="calc-campo"><span>Antigüedad</span><select id="calc-ant">{sel}</select></label>'
                 if len(opciones) > 1 else f'<select id="calc-ant" hidden>{sel}</select>')
    return f"""<section class="seccion" aria-labelledby="t-calc">
  <h2 id="t-calc">Calculadora: ¿cuánto vale una vivienda en {nom}?</h2>
  <div class="tarjeta calc">
    <div class="calc-fila">
      <label class="calc-campo"><span>Superficie construida (m²)</span><input id="calc-m2" type="number" inputmode="decimal" min="1" max="100000" step="1" value="80"></label>
      {campo_ant}
    </div>
    <p class="calc-res" aria-live="polite"><span class="etiqueta">Valor estimado</span> <strong id="calc-total" class="num">—</strong></p>
    <p class="dato-meta" id="calc-expl">Superficie × valor tasado medio de {nom} ({periodo_txt(p)}). Es una estimación orientativa con la media oficial, no una tasación de tu vivienda.</p>
  </div>
</section>
<script>(function(){{var m=document.getElementById('calc-m2'),a=document.getElementById('calc-ant'),t=document.getElementById('calc-total');
function f(){{var x=Number(m.value),v=Number(a.value);if(!isFinite(x)||x<1||x>100000||!isFinite(v)){{t.textContent='Introduce entre 1 y 100.000 m²';return;}}
t.textContent=Math.round(x*v).toLocaleString('es-ES')+' €';}}m.addEventListener('input',f);a.addEventListener('change',f);f();}})();</script>
"""


def construir_vivienda(tema, ficha, meta, cuerpo_md):
    f = ficha
    p = f["periodo"]
    tarjetas = []
    lin = [f"{pct(f['var_anual']['valor'])} en un año · {pct(f['var_trimestral']['valor'])} en el último trimestre",
           f"España: {euros(f['espana']['valor'], 1)} €/m² ({pct(f['diferencia_espana_pct']['valor'])} de diferencia)"]
    if f.get("posicion_ccaa"):
        lin.append(f"Puesto {f['posicion_ccaa']['valor']} de {f['posicion_ccaa']['de']} comunidades y ciudades autónomas")
    if f.get("posicion_provincias"):
        lin.append(f"Puesto {f['posicion_provincias']['valor']} de {f['posicion_provincias']['de']} provincias")
    if f.get("posicion_municipios"):
        lin.append(f"Puesto {f['posicion_municipios']['valor']} de {f['posicion_municipios']['de']} municipios con dato · "
                   f"{euros(f['tasaciones']['valor'])} tasaciones en el trimestre")
        lin.append(f"Provincia de {html.escape(f['nombre_provincia'])}: {euros(f['valor_provincia']['valor'], 1)} €/m²")
    tarjetas.append(tarjeta("Valor tasado medio · vivienda libre", euros(f["valor_tasado"]["valor"], 1), "€/m² construido", lin,
                            cita_fuente(f["fuente_vt"], p)))
    s = f.get("suelo_tramo") or f.get("suelo_total")
    clave = "fuente_suelo_tramo" if f.get("suelo_tramo") else "fuente_suelo_total"
    if s:
        ambito = (f"de la comunidad ({html.escape(f['nombre'])})" if f.get("es_ccaa")
                  else f"de la provincia de {html.escape(f['nombre_provincia'])}")
        lin_s = [f"{pct(s['var_anual'])} en un año · {html.escape(s['nombre_tramo'])} {ambito}",
                 f"{euros(f['transacciones_suelo']['valor'])} compraventas de suelo en {'la comunidad' if f.get('es_ccaa') else 'la provincia'} en el trimestre"]
        if s["periodo"] != s["ultimo_publicado"]:
            lin_s.append(f"<span class='chip alerta'>Sin dato en {periodo_txt(s['ultimo_publicado'])}: último disponible</span>")
        tarjetas.append(tarjeta("Precio medio del suelo urbano · terreno sin edificar", euros(s["valor"], 2), "€/m² de terreno", lin_s,
                                cita_fuente(f[clave], s["periodo"])))
    fuentes = []
    vistas = set()
    for k in ("fuente_vt", "fuente_suelo_total", "fuente_suelo_tramo", "fuente_transacciones", "fuente_poblacion"):
        fu = f.get(k)
        if fu and fu["id"] not in vistas:
            vistas.add(fu["id"])
            fuentes.append(f'<li><strong>{html.escape(fu["organismo"])}</strong> — {html.escape(fu["operacion"])}. {html.escape(fu["tabla"])}. '
                           f'<a href="{html.escape(fu["url"])}" rel="noopener noreferrer">Fichero</a> · '
                           f'<a href="{html.escape(fu["url_pagina"])}" rel="noopener noreferrer">Página</a>. '
                           + (f'Actualizado por la fuente el {fecha_es(fu["ultima_actualizacion_fuente"])}; ' if fu.get("ultima_actualizacion_fuente")
                              else f'Fecha de referencia de los datos: {fecha_es(f["poblacion"]["periodo"]) if k == "fuente_poblacion" else "—"}; ')
                           + f'descargado el {fecha_es(fu["fecha_descarga"])}. '
                           f'<em>{html.escape(fu["cita"])}</em>.</li>')
    # Nota de método: discreta, bajo los resultados
    orgs = []
    for k in ("fuente_vt", "fuente_suelo_total", "fuente_poblacion"):
        fu = f.get(k)
        if fu and fu["organismo"] not in orgs:
            orgs.append(fu["organismo"])
    nota = (f"Estimación calculada con datos oficiales de {html.escape(' y '.join(orgs))}, vigentes a "
            f"{fecha_es(f['fuente_vt']['ultima_actualizacion_fuente'])} ({periodo_txt(p)}). Tu caso concreto puede variar.")
    extra = ""
    if f.get("provincias_ccaa"):
        filas = "".join(
            f'<tr><td>{html.escape(nombre_para_slug(pr["nombre"]))}</td><td class="n">{euros(pr["valor"], 1)}</td>'
            f'<td class="n">{pct(pr["var_anual"])}</td><td class="n">{pr["posicion_provincias"] or "—"}</td></tr>'
            for pr in f["provincias_ccaa"]["lista"])
        extra = (f'<section class="seccion" aria-labelledby="t-provs">\n  <h2 id="t-provs">Sus provincias, una a una '
                 f'<span class="sub">{periodo_txt(p)}</span></h2>\n  <div class="tarjeta"><div class="tabla-scroll"><table>'
                 f"<thead><tr><th>Provincia</th><th class='n'>€/m²</th><th class='n'>En un año</th>"
                 f"<th class='n'>Puesto de {f['provincias_ccaa']['de_provincias']}</th></tr></thead><tbody>{filas}</tbody></table></div>"
                 f'<p class="dato-meta">{cita_fuente(f["fuente_vt"], p)}</p></div>\n</section>\n')
    zona_q = f"zona={f['provincia']}" + (f"&amp;muni={f['zona'][1:]}" if f["es_municipio"] else "") + "&amp;comp=ES"
    contenido = (FABRICA / "plantillas" / "vivienda_zona.html").read_text(encoding="utf-8")
    rep = {
        "{{H1}}": html.escape(meta.get("h1") or meta["titulo"]), "{{TITULAR}}": html.escape(meta["titulo"]),
        "{{CALCULADORA}}": calculadora_html(f), "{{ENTRADILLA}}": html.escape(meta["entradilla"]),
        "{{NOMBRE}}": html.escape(f["nombre"]), "{{PERIODO}}": periodo_txt(p),
        "{{TARJETAS}}": "\n".join(tarjetas), "{{GRAFICO}}": grafico_svg(f["serie"], f["serie_espana"], f["nombre"]),
        "{{TABLA}}": tabla_html(f["serie"], f["serie_espana"]), "{{TEXTO}}": md_a_html(cuerpo_md),
        "{{ENLACE_COMPARADOR}}": "../comparador-precio-m2/index.html#" + zona_q, "{{FUENTES}}": "\n".join(fuentes),
        "{{NOTA_METODO}}": nota, "{{EXTRA}}": extra, "{{RAIZ}}": "../../",
    }
    for k, v in rep.items():
        contenido = contenido.replace(k, v)
    # SEO mecánico (fabrica/lib/seo.py): título y descripción con la consulta al principio, canonical, OG y JSON-LD
    s_cfg = ESPACIO_CFG["robot"]["seo"]
    titulo_seo = seo.titulo_seo(f, s_cfg)
    desc_seo = seo.descripcion_seo(f, s_cfg)
    base = construir.config_sitio().get("url_base", "").strip().rstrip("/")
    url = f"{base}/{tema['categoria']}/{tema['slug']}/"
    migas = [("Inicio", f"{base}/"), ("Vivienda", f"{base}/vivienda/"), (seo.nombre_visible(f), url)]
    cab = seo.cabecera(url, titulo_seo, desc_seo, migas)
    return construir.pagina(meta.get("h1") or meta["titulo"], desc_seo, contenido, "../../",
                            actualizado=fecha_es(f["fuente_vt"]["ultima_actualizacion_fuente"]),
                            head_extra=cab, titulo_completo=titulo_seo)



# ---------------------------------------------------------------- vivienda de Francia y EE. UU.
def _tabla_cifras_intl(f):
    """[(etiqueta, valor ya escrito como debe aparecer en el texto)] de todas las cifras citables de una página de Francia/EE. UU."""
    loc = f["idioma"]
    n = lambda x, d=0: idiomas.numero(x, d, loc)  # noqa: E731
    out = []
    if f["tipo"] == "fr_municipio":
        dep = f["nombre_departamento"]
        out.append((f"Año de los datos DVF", str(f["periodo"])))
        out.append(("Mínimo de ventas exigido por tipo de bien para publicar una mediana", n(f["minimo_transacciones"])))
        for k in f["orden_tipos"]:
            x = f["tipos"][k]
            out += [(f"{k}: mediana del precio por m² de {f['nombre']} (€/m²)", n(x["valor"])),
                    (f"{k}: ventas registradas en la commune", n(x["n_transacciones"])),
                    (f"{k}: puesto en el département {dep}", f"{n(x['puesto_departamento']['valor'])} de {n(x['puesto_departamento']['de'])} communes con dato"),
                    (f"{k}: puesto en Francia", f"{n(x['puesto_francia']['valor'])} de {n(x['puesto_francia']['de'])} communes con dato"),
                    (f"{k}: commune más cara del département", f"{x['mas_cara']['nombre']}, {n(x['mas_cara']['valor'])} €/m²"),
                    (f"{k}: commune más barata del département", f"{x['mas_barata']['nombre']}, {n(x['mas_barata']['valor'])} €/m²")]
            if x["arriba"]:
                out.append((f"{k}: commune justo por encima en el ranking del département", f"{x['arriba']['nombre']}, {n(x['arriba']['valor'])} €/m²"))
            if x["abajo"]:
                out.append((f"{k}: commune justo por debajo", f"{x['abajo']['nombre']}, {n(x['abajo']['valor'])} €/m²"))
            if "valor_departamento" in x:
                out += [(f"{k}: mediana del département {dep} (€/m²)", n(x["valor_departamento"])),
                        (f"{k}: ventas del département", n(x["n_transacciones_departamento"])),
                        (f"{k}: diferencia con el département (%)", n(x["dif_departamento_pct"], 1)),
                        (f"{k}: puesto del département entre {n(x['puesto_del_departamento']['de'])}", n(x["puesto_del_departamento"]["valor"]))]
            if x["es_la_mas_cara"] or x["es_la_mas_barata"]:
                out.append((f"{k}: ¿es la más " + ("cara" if x["es_la_mas_cara"] else "barata") + " del département?", "sí"))
        if f.get("maison_vs_appartement_pct") is not None:
            out.append(("Diferencia maison frente a appartement en la commune (%)", n(f["maison_vs_appartement_pct"], 1)))
        faltan = [k for k in VI.TIPOS_FR if k not in f["tipos"]]
        if faltan:
            out.append(("Sin dato publicable (menos de 20 ventas): NO lo menciones con cifras", ", ".join(faltan)))
    elif f["tipo"] == "es_renta_municipio":
        dep, ca, nom = f["nombre_provincia"], f["nombre_ccaa"], f["nombre"]
        out.append(("Año de la renta (Atlas de distribución de renta de los hogares, INE)", str(f["anio"])))
        etiq = {"neta_persona": "renta neta media por persona (€ al año)", "neta_hogar": "renta neta media por hogar (€ al año)"}
        for k in f["orden_indicadores"]:
            x = f["indicadores"][k]
            e_ = etiq[k]
            out += [(f"{nom}: {e_}", n(x["valor"])),
                    (f"Provincia de {dep}: {e_}", n(x["valor_provincia"])), (f"{ca}: {e_}", n(x["valor_ccaa"])), (f"España: {e_}", n(x["valor_nacional"])),
                    (f"{k}: diferencia con la provincia (%)", n(x["dif_provincia_pct"], 1)), (f"{k}: diferencia con la comunidad (%)", n(x["dif_ccaa_pct"], 1)),
                    (f"{k}: diferencia con España (%)", n(x["dif_nacional_pct"], 1)),
                    (f"{k}: puesto entre los municipios de la provincia con dato", f"{n(x['puesto_provincia']['valor'])} de {n(x['puesto_provincia']['de'])}"),
                    (f"{k}: puesto entre los municipios de España con dato", f"{n(x['puesto_espana']['valor'])} de {n(x['puesto_espana']['de'])}"),
                    (f"{k}: puesto de la provincia entre las {n(x['puesto_de_la_provincia']['de'])} provincias", n(x["puesto_de_la_provincia"]["valor"])),
                    (f"{k}: municipio de mayor renta de la provincia", f"{x['mas_alta']['nombre']}, {n(x['mas_alta']['valor'])} €"),
                    (f"{k}: municipio de menor renta de la provincia", f"{x['mas_baja']['nombre']}, {n(x['mas_baja']['valor'])} €")]
            if x["arriba"]:
                out.append((f"{k}: municipio justo por encima en la provincia", f"{x['arriba']['nombre']}, {n(x['arriba']['valor'])} €"))
            if x["abajo"]:
                out.append((f"{k}: municipio justo por debajo en la provincia", f"{x['abajo']['nombre']}, {n(x['abajo']['valor'])} €"))
        et2 = {"bruta_persona": "renta bruta media por persona (€)", "bruta_hogar": "renta bruta media por hogar (€)",
               "media_uc": "media de la renta por unidad de consumo (€)", "mediana_uc": "mediana de la renta por unidad de consumo (€)"}
        out += [(f"{nom}: {et2[k]}", n(v)) for k, v in (f.get("otros") or {}).items()]
        if f.get("mediana_vs_media_pct") is not None:
            out.append(("Diferencia de la mediana frente a la media por unidad de consumo (%)", n(f["mediana_vs_media_pct"], 1)))
        out.append((f"Municipios de la provincia de {dep} con dato publicado", n(f["n_municipios_provincia"])))
    else:
        s = f["nombre_estado"]
        m = VI.metrica(f)
        cifra = {"home_value": "Valor mediano", "rent": "Alquiler bruto mediano mensual", "income": "Renta mediana anual de los hogares"}[m]
        out += [("Periodo de la encuesta ACS 5 años", f"{f['anio_inicio']}-{f['anio_fin']}"),
                (f"{cifra} en {f['nombre']} (USD)", n(f["valor"])),
                ("Margen de error (USD) y nivel de confianza (%)", (n(f["margen_error_90"]) if f.get("margen_error_90") else "sin dato") + f" al {f['nivel_confianza']} %"),
                ("Extremo inferior del intervalo (USD)", n(f["intervalo_bajo"]) if f.get("intervalo_bajo") else "sin dato"),
                ("Extremo superior del intervalo (USD)", n(f["intervalo_alto"]) if f.get("intervalo_alto") else "sin dato"),
                (f"{cifra} del estado de {s} (USD, ACS 5 años)", n(f["valor_estado"])),
                ("Margen de error del estado (USD)", n(f["margen_error_estado"]) if f.get("margen_error_estado") else "sin dato"),
                ("Diferencia con el estado (%)", n(f["dif_estado_pct"], 1)), ("Diferencia con el estado (USD)", n(f["dif_estado_usd"])),
                (f"Puesto entre los condados de {s} con estimación", f"{n(f['puesto_estado']['valor'])} de {n(f['puesto_estado']['de'])}"),
                ("Puesto entre los condados de EE. UU. con estimación", f"{n(f['puesto_pais']['valor'])} de {n(f['puesto_pais']['de'])}"),
                (f"Puesto del estado entre los 50 estados y D. C.", f"{n(f['puesto_del_estado']['valor'])} de {n(f['puesto_del_estado']['de'])}"),
                ("Condado de mayor cifra del estado", f"{f['condado_mas_caro']['nombre']}, {n(f['condado_mas_caro']['valor'])}"),
                ("Condado de menor cifra del estado", f"{f['condado_mas_barato']['nombre']}, {n(f['condado_mas_barato']['valor'])}")]
        if f["arriba"]:
            out.append(("Condado justo por encima en el ranking del estado", f"{f['arriba']['nombre']}, {n(f['arriba']['valor'])}"))
        if f["abajo"]:
            out.append(("Condado justo por debajo", f"{f['abajo']['nombre']}, {n(f['abajo']['valor'])}"))
        if "valor_pais" in f:
            out += [(f"{cifra} del total de EE. UU. (USD, ACS 5 años)", n(f["valor_pais"])),
                    ("Margen de error del total de EE. UU. (USD)", n(f["margen_error_pais"]) if f.get("margen_error_pais") else "sin dato"),
                    ("Diferencia con el total de EE. UU. (%)", n(f["dif_pais_pct"], 1)), ("Diferencia con el total de EE. UU. (USD)", n(f["dif_pais_usd"]))]
        out.append(("Condados de EE. UU. sin estimación publicada (no tienen página)", n(f["n_condados_sin_dato_pais"])))
    return out


def escribir_encargo_intl(esp, pieza, brief, f, cifras, motivo, comentarios=()):
    """Encargo de redacción de una página de vivienda de Francia o EE. UU. (texto en el idioma del país, solo con cifras de la ficha)."""
    loc = f["idioma"]
    inf = idiomas.info(loc)
    fr = loc == "fr"
    tabla = "\n".join(f"- {k}: {v}" for k, v in _tabla_cifras_intl(f))
    bloque_user = ""
    if comentarios:
        bloque_user = ("\n## Comentarios del usuario sobre la versión anterior (INSTRUCCIONES OBLIGATORIAS)\n"
                       "El usuario devolvió esta página. Aplica sus comentarios, tal cual los escribió, en el texto nuevo:\n\n"
                       + "\n\n".join(f"### {c.get('fecha', '')} · {c.get('decision', '')}\n{c.get('comentario') or '(sin comentario)'}" for c in comentarios) + "\n")
    es = loc == "es"
    m = VI.metrica(f) if f["tipo"] == "us_condado" else None
    fmt_nota = ("en francés de Francia (vouvoiement; decimales con coma, miles con ESPACIO FINO INSECABLE U+202F como en la tabla, euros con «€»)" if fr
                else "en español de España (decimales con coma, miles con punto —los números de cuatro cifras sin separador—, euros con «€» tras la cifra)" if es
                else "en inglés de EE. UU. (decimales con punto, miles con coma, dólares con «$»)")
    ej_titulo = ("(titular de la sección de texto en francés, máx. 70 caracteres, sin copiar el H1 de la página)" if fr
                 else "(titular de la sección de texto en español, máx. 70 caracteres, sin copiar el H1 de la página)" if es
                 else "(headline of the text section in English, max. 70 characters, not a copy of the page H1)")
    aviso = ("Es una mediana de ventas reales registradas, no un precio de anuncio ni una tasación." if fr else
             "Es la renta tributaria del año que publica el INE (registros administrativos, no una encuesta) y es una media del municipio: no dice cuánto gana una persona ni un hogar concreto." if es else
             "It is a survey estimate with a margin of error, not an asking rent, a salary or a sale price." if m in ("rent", "income") else
             "It is an owner-reported survey estimate with a margin of error, not a sale price or an appraisal.")
    util = ("Útil para alguien que quiere comprar, vender o comparar." if m != "income" and not es else
            "Útil para alguien que se plantea mudarse, comparar zonas o entender el nivel de renta del municipio." if es else
            "Útil para alguien que compara zonas donde vivir o trabajar.")
    tema_txt = ("vivienda" if m in (None, "home_value") and not es else "alquiler" if m == "rent" else "renta")
    texto = f"""# Encargo de redacción · {pieza['slug']} ({tema_txt} · {inf['pais']})

Motivo: {motivo}
{bloque_user}
Escribe el fichero `fabrica/redaccion/{pieza['slug']}.md` con esta cabecera y un texto propio {fmt_nota}.
País y versión: {inf['pais']} ({inf['lang']}). Texto para lectores de ese país, NO una traducción de una página española.

```
---
tema: {pieza['tema']}
titulo: {ej_titulo}
descripcion: (meta descripción en el idioma de la página, máx. 155 caracteres)
entradilla: (una o dos frases en el idioma de la página)
periodo_datos: {brief['periodo']}
redactado_por: IA (indica el modelo) / persona
fecha: AAAA-MM-DD
---
```

## Reglas (las comprueba el control de calidad, que es bloqueante)
- Entre {esp.config['calidad']['min_palabras_texto']} y {esp.config['calidad']['max_palabras_texto']} palabras (objetivo 220–450). {util}
- SOLO puedes escribir cifras de la tabla de abajo, escritas EXACTAMENTE como están (mismo formato del idioma y mismo redondeo o menos decimales),
  años o enteros pequeños (hasta {esp.config['calidad']['enteros_libres_hasta']}). Cualquier otro número rechaza la pieza. No calcules cifras nuevas.
- Nada inventado: no atribuyas causas que los datos no muestran (turismo, tipos de interés, barrios, población, transporte, obras...).
  No digas nada de la commune/condado/municipio que no esté en la tabla. {aviso}
- No menciones portales inmobiliarios ni copies textos de otras webs.
- Texto propio y distinto de las demás páginas: el control rechaza textos parecidos (similitud > {esp.config['calidad']['max_similitud']}). Estructura el texto según
  los rasgos propios de ESTA página (qué cifra destaca, qué posición ocupa, qué contraste hay) y usa un arranque, un orden de párrafos y unos subtítulos propios.
- La plantilla ya muestra las cifras, el gráfico, la tabla de posición, el aviso y las fuentes; no las repitas como lista, interprétalas.
- Puedes usar párrafos, subtítulos «### », listas «- » y **negritas**.

## Ángulo
{brief['angulo']}

## Dato único de esta página
""" + "\n".join(f"- {x}" for x in brief["dato_unico"]) + f"""

## Cifras disponibles ({f['nombre']}, {brief['periodo']})
{tabla}

Lista completa de valores citables (para referencia): {', '.join(f'{c:.2f}'.rstrip('0').rstrip('.') for c in sorted(set(cifras))[:300])}
"""
    esp.encargos.mkdir(parents=True, exist_ok=True)
    (esp.encargos / f"{pieza['slug']}.md").write_text(texto, encoding="utf-8")

# ---------------------------------------------------------------- calculadoras
NOTAS_IDIOMA = {
    "es": "español de España (decimales con coma, miles con punto, euros con «€»)",
    "en-us": "inglés de EE. UU. (decimales con punto, miles con coma, dólares con «$», unidades en libras y kilos donde proceda)",
    "en-gb": "inglés británico del Reino Unido (decimales con punto, miles con coma, libras esterlinas con «£», ortografía británica: calculator, colour, metres; unidades métricas y stones donde proceda)",
    "de": "alemán de Alemania (Sie-Form; decimales con coma, miles con punto, euros con «€»)",
    "fr": "francés de Francia (vouvoiement; decimales con coma, miles con espacio, euros con «€»)",
    "it": "italiano de Italia (forma «tu»; decimales con coma, miles con punto, euros con «€»)",
}


def escribir_encargo_calculadora(esp, pieza, brief, f, cifras, motivo, comentarios=()):
    """Encargo de redacción de una calculadora: fórmula, casos de prueba y cifras que el texto puede citar."""
    loc = pieza.get("idioma") or "es"
    numf = (lambda x, d=2: fmt_num(x, d)) if loc == "es" else (lambda x, d=2: idiomas.numero(x, d, loc))
    casos = "\n".join(f"- Entrada {json.dumps(c['entrada'], ensure_ascii=False)} → resultado {numf(c['esperado'], 2)}"
                      + (f" ({'; '.join(f'{k}: {numf(v, 2)}' if isinstance(v, (int, float)) else f'{k}: {v}' for k, v in c['esperado_detalle'].items())})"
                         if c.get("esperado_detalle") else "") for c in f["casos_prueba"])
    bloque_user = ""
    if comentarios:
        bloque_user = ("\n## Comentarios del usuario sobre la versión anterior (INSTRUCCIONES OBLIGATORIAS)\n"
                       + "\n\n".join(f"### {c.get('fecha', '')} · {c.get('decision', '')}\n{c.get('comentario') or '(sin comentario)'}"
                                     for c in comentarios) + "\n")
    inf = idiomas.info(loc)
    texto = f"""# Encargo de redacción · {pieza['slug']} (calculadora)

Motivo: {motivo}
{bloque_user}
Escribe el fichero `fabrica/redaccion/{pieza['slug']}.md` con esta cabecera y un texto propio en {NOTAS_IDIOMA[loc]}.
País y versión: {inf['pais']} ({inf['lang']}). No es una traducción del texto español: usa los términos, unidades y normas propios de ese país.

```
---
tema: {pieza['tema']}
titulo: (titular de la sección de texto, máx. 70 caracteres)
h1: (H1 de la página, máx. 70 caracteres, con la consulta principal al principio)
titulo_seo: (<title> completo, ENTRE 50 Y 60 caracteres, natural en el idioma)
descripcion: (meta description, ENTRE 140 Y 160 caracteres)
entradilla: (una o dos frases)
periodo_datos: {brief['periodo']}
redactado_por: IA (indica el modelo) / persona
fecha: AAAA-MM-DD
---
```

## Reglas (las comprueba el control de calidad, que es bloqueante)
- Entre 300 y 500 palabras. Útil, propio; explica la fórmula, un ejemplo resuelto con los números de un caso de
  prueba y los límites de la calculadora.
- SOLO puedes escribir cifras de la lista de abajo (casos de prueba y su resultado) o enteros pequeños (hasta
  {esp.config['calidad']['enteros_libres_hasta']}) y años. Cualquier otro número rechaza la pieza. No inventes cifras ni afirmaciones sobre
  normativa, porcentajes «recomendados» o rentabilidades. Escribe los números con el formato del idioma ({NOTAS_IDIOMA[loc].split('(')[1].rstrip(')')}).
- La página ya incluye el aviso orientativo, la nota de método y la fuente; no los repitas literalmente.
- No menciones portales inmobiliarios ni copies textos de otras webs. Texto distinto de las demás calculadoras.
- Puedes usar párrafos, subtítulos «### », listas «- » y **negritas**.

## Calculadora
{f['descripcion']}

Fórmula: {f['formula']}
Fuente ({f['tipo_fuente']}): {f['fuente']} — {f['url_fuente']}

## Casos de prueba (ya verificados; usa uno como ejemplo resuelto)
{casos}

Lista completa de valores citables (para referencia): {', '.join(f'{c:.2f}'.rstrip('0').rstrip('.') for c in sorted(set(cifras))[:600])}
"""
    esp.encargos.mkdir(parents=True, exist_ok=True)
    (esp.encargos / f"{pieza['slug']}.md").write_text(texto, encoding="utf-8")


def _enlazar(texto: str) -> str:
    return re.sub(r"(https?://[^\s<)]+[^\s<).,])", r'<a href="\1" rel="noopener noreferrer">\1</a>', html.escape(texto))


def fuentes_calculadora(f, datos, loc="es"):
    c = idiomas.chrome(loc)
    n = len(f["casos_prueba"])
    li = [f'<li><strong>{html.escape(f["fuente"])}</strong>. <a href="{html.escape(f["url_fuente"])}" rel="noopener noreferrer">{html.escape(c["enlace_fuente"])}</a> '
          f'({c["fuente_oficial"] if f["tipo_fuente"] == "oficial" else c["fuente_cientifica"]}). '
          f'{html.escape(c["formula_comprobada"].format(n=n, fecha=idiomas.fecha(f["verificado_el"], loc)))}</li>']
    for r in f.get("referencias") or []:
        li.append(f"<li>{_enlazar(r)}</li>")
    for fu in datos.get("fuentes_datos") or []:
        li.append(f'<li><strong>{html.escape(fu["organismo"])}</strong> — {html.escape(fu["operacion"])}. {html.escape(fu["tabla"])}. '
                  f'<a href="{html.escape(fu["url"])}" rel="noopener noreferrer">Fichero</a> · '
                  f'<a href="{html.escape(fu["url_pagina"])}" rel="noopener noreferrer">Página</a>. '
                  f'Actualizado por la fuente el {fecha_es(fu["ultima_actualizacion_fuente"])}; descargado el {fecha_es(fu["fecha_descarga"])}. '
                  f'<em>{html.escape(fu["cita"])}</em>.</li>')
    return "\n".join(li)


SIMBOLOS = {"EUR": "€", "USD": "$", "GBP": "£"}


def construir_calculadora(tema, f, datos, meta, cuerpo_md):
    loc = tema.get("idioma") or "es"
    inf = idiomas.info(loc)
    c = idiomas.chrome(loc)
    cdir = calc.dir_calculadora(f["id"])
    idi = leer_json(cdir / "idiomas" / f"{loc}.json")
    cm = idi["meta"]
    com = leer_json(FABRICA / "calculadoras" / "comun_i18n.json")[loc]
    tt = dict(idi["t"])
    for k, v in com.items():
        tt.setdefault(k, v)
    plantilla = (FABRICA / "plantillas" / "calculadora.html").read_text(encoding="utf-8")
    periodo = datos.get("periodo_datos")
    pie = c["pie_fuentes"]
    if periodo:
        pie = calc.frase_periodo(periodo, loc) + " " + pie
    raiz = idiomas.raiz_relativa(loc)
    base = construir.config_sitio().get("url_base", "").strip().rstrip("/")
    url = idiomas.url_publica(base, loc, tema["slug"]) if loc != "es" else f"{base}/{tema['categoria']}/{tema['slug']}/"
    idx_rel = f"{idiomas.dir_indice(loc)}/index.html"
    if loc == "es":
        migas_html = (f'<a href="{raiz}index.html">{c["inicio"]}</a> › <a href="{raiz}{idx_rel}">{c["calculadoras"]}</a> › {html.escape(cm["nombre_corto"])}')
        migas = [(c["inicio"], f"{base}/"), (c["calculadoras"], f"{base}/{idiomas.dir_indice(loc)}/"), (meta["h1"], url)]
        enlace_como = f' <a href="{raiz}como-calculamos.html">{c["como_calculamos"]}</a>'
    else:
        migas_html = f'<a href="{raiz}{idx_rel}">{html.escape(c["calculadoras"])}</a> › {html.escape(cm["nombre_corto"])}'
        migas = [(c["calculadoras"], f"{base}/{idiomas.dir_indice(loc)}/"), (meta["h1"], url)]
        enlace_como = ""
    formulario = (cdir / "formulario.html").read_text(encoding="utf-8")
    for k, v in tt.items():
        formulario = formulario.replace("{{T_" + k + "}}", html.escape(v))
    formulario = formulario.replace("{{MONEDA}}", SIMBOLOS.get(inf["moneda"], inf["moneda"]))
    rep = {
        "{{MIGAS}}": migas_html, "{{H1}}": html.escape(meta["h1"]),
        "{{ENTRADILLA}}": html.escape(meta["entradilla"]), "{{AVISO_TITULO}}": html.escape(cm["aviso_titulo"]),
        "{{AVISO_TEXTO}}": html.escape(cm["aviso_texto"]), "{{FORMULARIO}}": formulario,
        "{{CSS_CALC}}": (FABRICA / "calculadoras" / "calc.css").read_text(encoding="utf-8"),
        "{{T_COMO_SE_CALCULA}}": html.escape(c["como_se_calcula"]), "{{T_FUENTES}}": html.escape(c["fuentes"]),
        "{{FORMULA}}": cm["formula_html"], "{{NOTA_METODO}}": html.escape(cm["nota_metodo"]), "{{ENLACE_COMO}}": enlace_como,
        "{{TITULAR}}": html.escape(meta["titulo"]), "{{TEXTO}}": md_a_html(cuerpo_md),
        "{{FUENTES}}": fuentes_calculadora(f, datos, loc), "{{PIE_FUENTES}}": html.escape(pie),
    }
    contenido = plantilla
    for k, v in rep.items():
        contenido = contenido.replace(k, v)
    comun = (FABRICA / "calculadoras" / "comun_ui.js").read_text(encoding="utf-8")
    cfg_js = dict(idi["cfg"])
    cfg_js.update({"locale": inf["js_locale"], "moneda": inf["moneda"]})
    scripts = ""
    if datos.get("datos_incrustados") is not None:
        scripts += '<script id="calc-datos">var DATOS=' + construir.json_para_script(datos["datos_incrustados"]) + ";</script>\n"
    scripts += '<script id="calc-puro">\n' + (cdir / "puro.js").read_text(encoding="utf-8") + "\n</script>\n"
    scripts += ('<script id="calc-i18n">var I18N=' + construir.json_para_script({"t": tt, "err": idi["err"], "c": com})
                + ";var CFG=" + construir.json_para_script(cfg_js) + ";</script>\n")
    scripts += '<script id="calc-ui">\n' + comun + "\n" + (cdir / "ui.js").read_text(encoding="utf-8") + "\n</script>"
    alternos = idiomas.alternos_de(tema, catalogo(), base)
    cab = seo.cabecera(url, meta["titulo_seo"], meta["descripcion"], migas, "herramienta", cm.get("app_categoria", "FinanceApplication"),
                       loc=loc, alternos=alternos)
    act = datos.get("actualizado") or f["verificado_el"]
    return construir.pagina(meta["h1"], meta["descripcion"], contenido, raiz, scripts,
                            fecha_es(act) if loc == "es" else idiomas.fecha(act, loc), cab,
                            titulo_completo=meta["titulo_seo"], loc=loc)


ESPACIO_CFG: dict = {}


def main():
    esp, a = arrancar("e5")
    ESPACIO_CFG.update(esp.config)
    d = esp.dir_lote(a.lote)
    piezas = esp.piezas(d.name)
    temas = catalogo()
    # Las piezas que esperaban redacción vuelven a la cola de esta estación
    for p in piezas:
        if p["estado"] == "esperando_redaccion":
            p["estado"] = "en_proceso"
    n = 0
    for p in activas(piezas):
        t = temas[p["tema"]]
        brief = leer_json(d / p["id"] / "brief.json")
        datos = leer_json(d / p["id"] / "datos.json")
        ruta = esp.redaccion / f"{p['slug']}.md"
        motivo = None
        meta = cuerpo = None
        comentarios = p.get("comentarios_usuario") or []
        if not ruta.exists():
            motivo = "no hay texto redactado todavía"
        elif hashlib.sha256(ruta.read_bytes()).hexdigest() in (p.get("textos_devueltos") or []):
            motivo = "el texto actual es el que devolviste: hay que reescribirlo siguiendo tus comentarios"
        else:
            try:
                meta, cuerpo = leer_redaccion(ruta)
                if meta["periodo_datos"] != brief["periodo"]:
                    motivo = f"el texto se escribió con datos de {meta['periodo_datos']} y ahora hay {brief['periodo']}"
                elif meta["tema"] != p["tema"]:
                    motivo = f"el texto es del tema {meta['tema']}, no de {p['tema']}"
            except ValueError as e:
                motivo = f"texto mal formado: {e}"
        p["estacion"] = "e5"
        if motivo:
            if not esp.ia_ya_contada(p["id"]):
                permitido, porque = esp.ia_permite()
                if not permitido:
                    p["estado"] = "esperando_redaccion"
                    p["motivo"] = f"Pausa por tope de IA: {porque}. No se ha creado el encargo; se reintenta en la próxima ejecución."
                    esp.log("e5", "aviso", f"{p['slug']}: {p['motivo']}")
                    esp.aviso("pausa_tope", f"{p['slug']}: {porque}. No se ha creado el encargo de redacción y la pieza espera.")
                    esp.anotar_registro(p)
                    continue
                esp.ia_registrar(p["id"], "redaccion")
            if VI.es_intl(t):
                escribir_encargo_intl(esp, p, brief, datos["ficha"], datos["cifras_citables"], motivo, comentarios)
            elif t["categoria"] == "calculadoras":
                escribir_encargo_calculadora(esp, p, brief, datos["calculadora"], datos["cifras_citables"], motivo, comentarios)
            else:
                escribir_encargo(esp, p, brief, datos["ficha"], datos["cifras_citables"], motivo, comentarios)
            p["estado"] = "esperando_redaccion"
            p["motivo"] = f"Esperando redacción ({motivo}). Encargo en encargos/{p['slug']}.md"
            esp.log("e5", "aviso", f"{p['slug']}: {p['motivo']}")
        else:
            if VI.es_intl(t):
                meta["h1"] = VI.h1(datos["ficha"], ESPACIO_CFG["robot"]["seo"].get("max_h1", 70))
                base = construir.config_sitio().get("url_base", "").strip().rstrip("/")
                pagina = PI.construir_pagina(t, datos["ficha"], meta, md_a_html(cuerpo), construir, base)
            elif t["categoria"] == "calculadoras":
                meta["h1"] = meta.get("h1") or meta["titulo"]
                meta.setdefault("titulo_seo", meta["titulo"])
                pagina = construir_calculadora(t, datos["calculadora"], datos, meta, cuerpo)
            else:
                meta["h1"] = seo.h1_descriptivo(datos["ficha"], ESPACIO_CFG["robot"]["seo"].get("max_h1", 70))
                pagina = construir_vivienda(t, datos["ficha"], meta, cuerpo)
            (d / p["id"] / "index.html").write_text(pagina, encoding="utf-8")
            (d / p["id"] / "texto.txt").write_text(texto_plano(cuerpo), encoding="utf-8")
            escribir_json(d / p["id"] / "redaccion_meta.json", meta)
            p["titulo"] = meta["h1"]
            p["titular"] = meta["titulo"]
            p["motivo"] = None
            n += 1
            esp.log("e5", "info", f"{p['slug']}: página construida ({len(pagina) // 1024} KB)")
        esp.anotar_registro(p)
    esp.guardar_piezas(piezas, d.name)
    esp.estacion("e5", "ok", n)
    return 0


if __name__ == "__main__":
    sys.exit(main())
