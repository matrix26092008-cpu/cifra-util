"""HTML de las páginas de vivienda de Francia y EE. UU. (plantilla fabrica/plantillas/vivienda_intl.html) y de sus índices.

Todo lo que no es el texto redactado sale de los datos de la ficha (fabrica/lib/vivienda_intl.py): tarjetas, gráfico de barras
(SVG sin recursos externos), tabla de posición y fuentes. Las etiquetas fijas van en el idioma del país (TXT).
"""
from __future__ import annotations

import html

import idiomas
import vivienda_intl as VI
from fabrica_comun import FABRICA

e = html.escape

TXT = {
    "fr": {
        "migas_raiz": "Prix immobilier en France", "cifras": "Les chiffres de {n}", "comparacion": "{n} face au département ({d})",
        "ranking": "Où se situe {n} dans le département", "relacionadas": "Pages liées", "fuentes": "Sources",
        "rel_depto": "Tous les prix immobilier du département {d}", "rel_pais": "Prix immobilier en France par département",
        "etiquetas": {"appartement": "Appartement", "maison": "Maison"},
        "tarjeta": "{t} · prix médian au m²", "ud": "€/m²",
        "ventas": "{n} ventes enregistrées en {y} dans la commune", "vs_depto": "Département {d} : {v} €/m² ({p} d'écart)",
        "puesto_depto": "{p}e sur {de} communes du département avec un prix pour ce type de bien",
        "puesto_francia": "{p}e sur {de} communes de France avec un prix pour ce type de bien",
        "maison_vs_app": "Maison face à appartement dans la commune : {p}",
        "col_ref": "Repère", "col_comm": "Commune", "col_valor": "Médiane €/m²",
        "mas_cara": "Commune la plus chère du département", "arriba": "Juste au-dessus", "abajo": "Juste en dessous",
        "mas_barata": "Commune la moins chère du département", "esta": "Cette commune",
        "leyenda_comm": "{n}", "leyenda_dep": "Département {d}",
        "nota": ("Médiane des prix de vente au m² calculée par Cifra Útil à partir des ventes DVF {y} enregistrées dans la commune "
                 "(appartements et maisons séparés, avec au moins {m} ventes par type). Ce sont des prix de vente réels, pas l'estimation d'un bien précis. "
                 "{frase}"),
        "ayuda": ("Écarts calculés ici avec les chiffres publiés : (valeur ÷ valeur de référence − 1) × 100. Texte rédigé avec l'aide d'une IA à partir de ces données "
                  "et relu par le contrôle qualité automatique (source, date, chiffres et originalité)."),
        "fuente_item": ("<strong>{org}</strong> — {op}. {tabla}. <a href=\"{url}\" rel=\"noopener noreferrer\">Fichier</a> · "
                        "<a href=\"{url_pagina}\" rel=\"noopener noreferrer\">Page du jeu de données</a> · "
                        "<a href=\"{lic}\" rel=\"noopener noreferrer\">Licence</a>. Fichier mis à jour par la source le {act} ; téléchargé le {desc}. <em>{cita}</em>."),
        "tabla_fuente": "DVF {y} : médiane du prix par m² (calcul propre de Cifra Útil à partir des ventes enregistrées ; la DGFiP ne publie pas cette médiane)",
        "cita": "Source : DGFiP, Demandes de valeurs foncières (DVF), via data.gouv.fr (Etalab), Licence Ouverte 2.0",
        "org": "Direction générale des Finances publiques (DGFiP), données publiées par Etalab",
        "idx_h1": "Prix immobilier au m² en France par commune et département", "idx_entradilla": (
            "{n} communes avec leur prix médian au m² (DVF {y}), classées par département. Chaque page compare la commune avec son département "
            "et indique sa source officielle et sa date."),
        "idx_titulo": "Prix immobilier au m² par commune en France (DVF {y})",
        "idx_desc": "{n} pages sur le prix immobilier au m² par commune en France : médiane des ventes DVF {y} (appartements et maisons), comparée au département.",
        "dep_titulo": "Prix immobilier au m² dans le département {d} ({c}) — DVF {y}",
        "dep_h1": "Prix immobilier au m² dans le département {d} : communes", "dep_entradilla": (
            "Prix médian au m² dans {k} communes du département {d} ({c}) avec dans chaque cas son classement et sa comparaison avec le département. Données DVF {y}."),
        "dep_desc": "Prix immobilier au m² dans {k} communes du département {d} ({c}) : médiane des ventes DVF {y} par commune, avec comparaison et classement.",
        "dep_lista": "Communes du département", "pais_lista": "Départements", "n_comunas": "{k} communes",
    },
    "en-us": {
        "migas_raiz": "Home values in the United States", "cifras": "The numbers for {n}", "comparacion": "{c} compared with {s}",
        "ranking": "Where {c} stands in {s}", "relacionadas": "Related pages", "fuentes": "Sources",
        "rel_depto": "Median home value by county in {s}", "rel_pais": "Median home value by county and state",
        "tarjeta": "Median home value · {c}", "ud": "median value of owner-occupied homes",
        "margen": "90% margin of error: ±${m} (range ${lo} to ${hi})",
        "vs_estado": "{s}: ${v} ({p} {sentido})", "sentido_up": "above", "sentido_down": "below", "sentido_igual": "same as the state",
        "puesto_estado": "Rank {p} of {de} counties in {s} with an estimate", "puesto_pais": "Rank {p} of {de} counties in the U.S. with an estimate",
        "puesto_estado_est": "{s} ranks {p} of {de} states and D.C. by median home value (ACS 5-year)",
        "col_ref": "Reference", "col_comm": "County", "col_valor": "Median value",
        "mas_cara": "Highest-value county in the state", "arriba": "Next one up", "abajo": "Next one down",
        "mas_barata": "Lowest-value county in the state", "esta": "This county",
        "nota": ("Median value of owner-occupied homes as reported by owners in the American Community Survey 5-year estimates ({y0}-{y1}), table B25077. "
                 "It is a survey estimate with a margin of error, not a sale price or an appraisal. {frase}"),
        "ayuda": ("Differences calculated here from the published figures: (value ÷ reference value − 1) × 100. Text drafted with AI assistance from this data "
                  "and reviewed by the automatic quality control (source, date, figures and originality)."),
        "fuente_item": ("<strong>{org}</strong> — {op}. {tabla}. <a href=\"{url}\" rel=\"noopener noreferrer\">Data file</a> · "
                        "<a href=\"{url_pagina}\" rel=\"noopener noreferrer\">Dataset page</a> · "
                        "<a href=\"{lic}\" rel=\"noopener noreferrer\">Terms of use</a>. File last updated by the source on {act}; downloaded on {desc}. <em>{cita}</em>."),
        "idx_h1": "Median home value by county in the United States", "idx_entradilla": (
            "{n} counties with their median home value (ACS {y0}-{y1}), grouped by state. Each page compares the county with its state "
            "and names its official source and date."),
        "idx_titulo": "Median Home Value by County and State (ACS {y0}-{y1})",
        "idx_desc": "{n} pages with the median home value of U.S. counties from the Census Bureau ACS {y0}-{y1}, each compared with its state and ranked.",
        "dep_titulo": "Median Home Value by County in {s} (ACS {y0}-{y1})",
        "dep_h1": "Median home value by county in {s}", "dep_entradilla": (
            "Median home value in {k} counties of {s} (ACS {y0}-{y1}), each one with its rank in the state and its comparison with the state median."),
        "dep_desc": "Median home value in {k} counties of {s} from the Census Bureau ACS {y0}-{y1}: value, margin of error, rank in the state and comparison with the state median.",
        "dep_lista": "Counties in {s}", "pais_lista": "States", "n_comunas": "{k} counties",
    },
}


def _f(loc, fecha_iso):
    return idiomas.fecha(fecha_iso, loc) if fecha_iso else "—"


def indice_dir(loc: str) -> str:
    return idiomas.dir_vivienda(loc)


# ------------------------------------------------------------------ gráfico y tabla
def _barras(filas: list[tuple[str, float, str, str]], aria: str, errores: dict[int, tuple[float, float]] | None = None) -> str:
    """Barras horizontales. filas = [(etiqueta, valor, texto_valor, color)]; errores = {fila: (bajo, alto)} (bigote)."""
    W, mi, md = 760, 8, 160
    alto_fila, sep = 20, 30
    mx = max([v for _, v, _, _ in filas] + [h for (_, h) in (errores or {}).values()]) or 1
    H = len(filas) * (alto_fila + sep) + 6
    ancho = W - mi - md
    s = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{e(aria)}">']
    for i, (et, v, txt, color) in enumerate(filas):
        y = 4 + i * (alto_fila + sep)
        w = max(2.0, v / mx * ancho)
        s.append(f'<text x="{mi}" y="{y + 12}" font-size="12" fill="var(--texto-2)">{e(et)}</text>')
        s.append(f'<rect x="{mi}" y="{y + 18}" width="{w:.1f}" height="{alto_fila - 6}" rx="3" fill="{color}"/>')
        if errores and i in errores:
            lo, hi = errores[i]
            x0, x1, yc = mi + lo / mx * ancho, mi + hi / mx * ancho, y + 18 + (alto_fila - 6) / 2
            s.append(f'<line x1="{x0:.1f}" x2="{x1:.1f}" y1="{yc:.1f}" y2="{yc:.1f}" stroke="var(--texto)" stroke-width="2"/>'
                     f'<line x1="{x0:.1f}" x2="{x0:.1f}" y1="{yc - 5:.1f}" y2="{yc + 5:.1f}" stroke="var(--texto)" stroke-width="2"/>'
                     f'<line x1="{x1:.1f}" x2="{x1:.1f}" y1="{yc - 5:.1f}" y2="{yc + 5:.1f}" stroke="var(--texto)" stroke-width="2"/>')
        xe = mi + (errores[i][1] if errores and i in errores else v) / mx * ancho
        s.append(f'<text x="{xe + 8:.1f}" y="{y + 18 + 11}" font-size="12" font-weight="600" fill="var(--texto)">{e(txt)}</text>')
    s.append("</svg>")
    return '<div class="grafico">' + "".join(s) + "</div>"


def _tabla(filas: list[tuple[str, str, str, bool]], t: dict) -> str:
    cuerpo = "".join("<tr" + (' class="actual" style="font-weight:700"' if resaltar else "") + f"><td>{e(ref)}</td><td>{e(nom)}</td><td class=\"n\">{e(val)}</td></tr>"
                     for ref, nom, val, resaltar in filas)
    return (f"<table><thead><tr><th>{e(t['col_ref'])}</th><th>{e(t['col_comm'])}</th><th class='n'>{e(t['col_valor'])}</th></tr></thead>"
            f"<tbody>{cuerpo}</tbody></table>")


def _tarjeta(titulo, cifra, unidad, lineas, pie):
    return (f'    <article class="tarjeta"><div class="etiqueta">{e(titulo)}</div>\n'
            f'      <div class="cifra num">{e(cifra)}<span class="ud">{e(unidad)}</span></div>\n'
            + "".join(f'      <div class="peq" style="margin-top:.3rem">{l}</div>\n' for l in lineas)
            + f'      <p class="dato-meta">{pie}</p></article>')


def _fuente_li(loc: str, fu: dict, org: str, op: str, tabla: str, cita: str) -> str:
    t = TXT[loc]
    op = op.replace("tabla ", "table ") if loc == "en-us" else op
    return "<li>" + t["fuente_item"].format(
        org=e(org), op=e(op), tabla=e(tabla), url=e(fu["url"]), url_pagina=e(fu["url_pagina"]), lic=e(fu["licencia"]),
        act=_f(loc, fu.get("ultima_actualizacion_fuente")), desc=_f(loc, fu["fecha_descarga"]), cita=e(cita)) + "</li>"


# ------------------------------------------------------------------ Francia
def _partes_fr(f: dict) -> dict:
    loc, t = "fr", TXT["fr"]
    n, dep, y = f["nombre"], f["nombre_departamento"], f["periodo"]
    fu = f["fuente_dvf"]
    pie = (f'{e(t["cita"])}. Médiane {e(y)} · fichier mis à jour par la source le {_f(loc, fu["ultima_actualizacion_fuente"])}.')
    tarjetas, filas_graf = [], []
    for k in f["orden_tipos"]:
        x = f["tipos"][k]
        lineas = [e(t["ventas"].format(n=idiomas.numero(x["n_transacciones"], 0, loc), y=y))]
        if "valor_departamento" in x:
            lineas.append(e(t["vs_depto"].format(d=dep, v=VI.eur(x["valor_departamento"], loc), p=VI.pct_txt(x["dif_departamento_pct"], loc))))
        lineas.append(e(t["puesto_depto"].format(p=x["puesto_departamento"]["valor"], de=x["puesto_departamento"]["de"])))
        lineas.append(e(t["puesto_francia"].format(p=idiomas.numero(x["puesto_francia"]["valor"], 0, loc), de=idiomas.numero(x["puesto_francia"]["de"], 0, loc))))
        if k == f["orden_tipos"][0] and f.get("maison_vs_appartement_pct") is not None:
            lineas.append(e(t["maison_vs_app"].format(p=VI.pct_txt(f["maison_vs_appartement_pct"], loc))))
        tarjetas.append(_tarjeta(t["tarjeta"].format(t=t["etiquetas"][k]), VI.eur(x["valor"], loc), " " + t["ud"], lineas, pie))
        filas_graf.append((f"{t['etiquetas'][k]} · {n}", x["valor"], f"{VI.eur(x['valor'], loc)} €/m²", "var(--serie-1)"))
        if "valor_departamento" in x:
            filas_graf.append((f"{t['etiquetas'][k]} · {t['leyenda_dep'].format(d=dep)}", x["valor_departamento"],
                               f"{VI.eur(x['valor_departamento'], loc)} €/m²", "var(--serie-2)"))
    grafico = _barras(filas_graf, f"{t['comparacion'].format(n=n, d=dep)} (€/m²)")
    k0, x0 = VI.principal(f)
    ref = [(t["mas_cara"], x0["mas_cara"]["nombre"], x0["mas_cara"]["valor"], x0["es_la_mas_cara"])]
    if x0["arriba"]:
        ref.append((t["arriba"], x0["arriba"]["nombre"], x0["arriba"]["valor"], False))
    ref.append((t["esta"], n, x0["valor"], True))
    if x0["abajo"]:
        ref.append((t["abajo"], x0["abajo"]["nombre"], x0["abajo"]["valor"], False))
    ref.append((t["mas_barata"], x0["mas_barata"]["nombre"], x0["mas_barata"]["valor"], x0["es_la_mas_barata"]))
    # sin repetir la misma commune dos veces (si es la más cara o la más barata)
    vistos, filas = set(), []
    for r, nom, val, res in ref:
        if (nom, val) in vistos:
            continue
        vistos.add((nom, val))
        filas.append((r, nom, f"{VI.eur(val, loc)} €/m²", res))
    tabla = _tabla(filas, t)
    titulo_rank = t["ranking"].format(n=n) + f" · {t['etiquetas'][k0].lower()}"
    org = t["org"]
    fuentes = _fuente_li(loc, fu, org, fu["operacion"], t["tabla_fuente"].format(y=y), t["cita"])
    return {"tarjetas": "\n".join(tarjetas), "grafico": grafico, "tabla": tabla, "titulo_rank": titulo_rank, "fuentes": fuentes,
            "nota": t["nota"].format(y=y, m=f["minimo_transacciones"], frase=idiomas.info(loc)["frase_nota"]),
            "titulo_cifras": t["cifras"].format(n=n), "titulo_comp": t["comparacion"].format(n=n, d=dep),
            "actualizado": fu["ultima_actualizacion_fuente"]}


# ------------------------------------------------------------------ EE. UU.
def _partes_us(f: dict) -> dict:
    loc, t = "en-us", TXT["en-us"]
    c, s, nest = f["nombre_condado"], f["nombre_estado"], f["nombre_estado"]
    fu, fe = f["fuente_condados"], f["fuente_estados"]
    usd = lambda x: "$" + idiomas.numero(x, 0, loc)  # noqa: E731
    pie = f'{e(fu["cita"])}. ACS 5-year, table B25077 · file last updated by the source on {_f(loc, fu["ultima_actualizacion_fuente"])}.'
    lineas = []
    if f.get("margen_error_90"):
        lineas.append(e(t["margen"].format(m=idiomas.numero(f["margen_error_90"], 0, loc), lo=idiomas.numero(f["intervalo_bajo"], 0, loc),
                                           hi=idiomas.numero(f["intervalo_alto"], 0, loc))))
    d = f["dif_estado_pct"]
    if d:
        lineas.append(e(t["vs_estado"].format(s=s, v=idiomas.numero(f["valor_estado"], 0, loc), p=idiomas.numero(abs(d), 1, loc) + "%",
                                              sentido=t["sentido_up"] if d > 0 else t["sentido_down"])))
    else:
        lineas.append(e(f"{s}: {usd(f['valor_estado'])} ({t['sentido_igual']})"))
    pe, pp = f["puesto_estado"], f["puesto_pais"]
    if pe["de"] > 1:
        lineas.append(e(t["puesto_estado"].format(p=pe["valor"], de=pe["de"], s=s)))
    lineas.append(e(t["puesto_pais"].format(p=idiomas.numero(pp["valor"], 0, loc), de=idiomas.numero(pp["de"], 0, loc))))
    tarjetas = [_tarjeta(t["tarjeta"].format(c=c), usd(f["valor"]), "", lineas, pie)]
    ps = f["puesto_del_estado"]
    tarjetas.append(_tarjeta(f"{s} · state median", usd(f["valor_estado"]), "",
                             [e(t["puesto_estado_est"].format(s=s, p=ps["valor"], de=ps["de"])),
                              e(f"90% margin of error: ±${idiomas.numero(f['margen_error_estado'], 0, loc)}") if f.get("margen_error_estado") else ""],
                             pie))
    filas_graf = [(c, f["valor"], usd(f["valor"]), "var(--serie-1)"), (s + " (state median)", f["valor_estado"], usd(f["valor_estado"]), "var(--serie-2)")]
    err = {0: (f["intervalo_bajo"], f["intervalo_alto"])} if f.get("margen_error_90") else None
    grafico = _barras(filas_graf, f"{t['comparacion'].format(c=c, s=s)} (USD)", err)
    ref = [(t["mas_cara"], f["condado_mas_caro"]["nombre"], f["condado_mas_caro"]["valor"], f["es_el_mas_caro"])]
    if f["arriba"]:
        ref.append((t["arriba"], f["arriba"]["nombre"], f["arriba"]["valor"], False))
    ref.append((t["esta"], f["nombre"], f["valor"], True))
    if f["abajo"]:
        ref.append((t["abajo"], f["abajo"]["nombre"], f["abajo"]["valor"], False))
    ref.append((t["mas_barata"], f["condado_mas_barato"]["nombre"], f["condado_mas_barato"]["valor"], f["es_el_mas_barato"]))
    vistos, filas = set(), []
    for r, nom, val, res in ref:
        if (nom, val) in vistos:
            continue
        vistos.add((nom, val))
        filas.append((r, nom, usd(val), res))
    fuentes = (_fuente_li(loc, fu, fu["organismo"], fu["operacion"], fu["tabla"], fu["cita"])
               + _fuente_li(loc, fe, fe["organismo"], fe["operacion"], fe["tabla"], fe["cita"]))
    return {"tarjetas": "\n".join(tarjetas), "grafico": grafico, "tabla": _tabla(filas, t), "titulo_rank": t["ranking"].format(c=c, s=s),
            "fuentes": fuentes, "nota": t["nota"].format(y0=f["anio_inicio"], y1=f["anio_fin"], frase=idiomas.info(loc)["frase_nota"]),
            "titulo_cifras": t["cifras"].format(n=f["nombre"]), "titulo_comp": t["comparacion"].format(c=c, s=s),
            "actualizado": fu["ultima_actualizacion_fuente"]}


# ------------------------------------------------------------------ página
def construir_pagina(tema: dict, f: dict, meta: dict, cuerpo_html: str, construir, base: str) -> str:
    """Página completa. `construir` = scripts/construir.py (plantilla común del sitio); `base` = URL base del sitio."""
    import seo
    loc = tema["idioma"]
    t = TXT[loc]
    p = _partes_fr(f) if loc == "fr" else _partes_us(f)
    carpeta = idiomas.dir_vivienda(loc)
    es_fr = loc == "fr"
    grupo = VI.slug_indice_depto(f["departamento"], f["nombre_departamento"]) if es_fr else VI.slug_indice_estado(f["nombre_estado"])
    nom_grupo = f["nombre_departamento"] if es_fr else f["nombre_estado"]
    nombre_corto = f["nombre"] if es_fr else f["nombre_condado"]
    migas_html = (f'<a href="../index.html">{e(t["migas_raiz"])}</a> › <a href="../{grupo}/index.html">{e(nom_grupo)}</a> › {e(nombre_corto)}')
    rel = [(f"../{grupo}/index.html", t["rel_depto"].format(d=nom_grupo, s=nom_grupo)), ("../index.html", t["rel_pais"])]
    plantilla = (FABRICA / "plantillas" / "vivienda_intl.html").read_text(encoding="utf-8")
    rep = {
        "{{MIGAS}}": migas_html, "{{H1}}": e(meta["h1"]), "{{ENTRADILLA}}": e(meta["entradilla"]),
        "{{T_CIFRAS}}": e(p["titulo_cifras"]), "{{PERIODO}}": e(f["periodo"]), "{{TARJETAS}}": p["tarjetas"],
        "{{NOTA_METODO}}": e(p["nota"]), "{{T_COMP}}": e(p["titulo_comp"]), "{{GRAFICO}}": p["grafico"],
        "{{T_RANK}}": e(p["titulo_rank"]), "{{TABLA}}": p["tabla"], "{{TITULAR}}": e(meta["titulo"]), "{{TEXTO}}": cuerpo_html,
        "{{T_REL}}": e(t["relacionadas"]), "{{REL}}": "".join(f'<li><a href="{e(h)}">{e(n)}</a></li>' for h, n in rel),
        "{{T_FUENTES}}": e(t["fuentes"]), "{{FUENTES}}": p["fuentes"], "{{AYUDA}}": e(t["ayuda"]),
    }
    contenido = plantilla
    for k, v in rep.items():
        contenido = contenido.replace(k, v)
    s_cfg = construir_cfg_seo()
    titulo_seo = VI.titulo_seo(f, s_cfg)
    desc = VI.descripcion_seo(f, s_cfg)
    url = f"{base}/{carpeta}/{tema['slug']}/"
    migas = [(t["migas_raiz"], f"{base}/{carpeta}/"), (nom_grupo, f"{base}/{carpeta}/{grupo}/"), (meta["h1"], url)]
    cab = seo.cabecera(url, titulo_seo, desc, migas, loc=loc)
    return construir.pagina(meta["h1"], desc, contenido, "../../../", actualizado=_f(loc, p["actualizado"]), head_extra=cab,
                            titulo_completo=titulo_seo, loc=loc, indice=carpeta)


def construir_cfg_seo() -> dict:
    from fabrica_comun import leer_json
    return leer_json(FABRICA / "config.json")["robot"]["seo"]


# ------------------------------------------------------------------ índices (los usa scripts/construir.py)
def indices(fabrica: list[dict], temas: dict, construir, base: str, sitio) -> int:
    """Índice por país y por département/estado con SOLO las páginas que están en el sitio. Devuelve cuántos índices escribe."""
    por_slug = {t["slug"]: t for t in temas.values() if t.get("tipo") in VI.TIPOS}
    n_idx = 0
    for loc, tipo in (("fr", VI.TIPO_FR), ("en-us", VI.TIPO_US)):
        t = TXT[loc]
        pub = [(por_slug[f["slug"]], f) for f in fabrica if f["slug"] in por_slug and por_slug[f["slug"]]["tipo"] == tipo]
        if not pub:
            continue
        carpeta = idiomas.dir_vivienda(loc)
        es_fr = loc == "fr"
        grupos: dict[str, list] = {}
        for tt, f in pub:
            if es_fr:
                clave = (tt["departamento"], tt["nombre_departamento"], VI.slug_indice_depto(tt["departamento"], tt["nombre_departamento"]))
            else:
                clave = (tt["estado"], tt["nombre_estado"], VI.slug_indice_estado(tt["nombre_estado"]))
            grupos.setdefault(clave, []).append((tt, f))
        U = None if es_fr else VI.cargar_us()
        y0, y1 = ("", "") if es_fr else (2020, 2024)
        y = VI.cargar_fr()["periodo"] if es_fr else ""
        for (cod, nombre, sl), items in grupos.items():
            items.sort(key=lambda x: x[0]["nombre_zona"])
            li = "".join(f'<li><a href="../{e(f["slug"])}/index.html">{e(tt["nombre_zona"] if es_fr else tt["nombre_zona"])}</a></li>' for tt, f in items)
            k = len(items)
            if es_fr:
                titulo = t["dep_titulo"].format(d=nombre, c=cod, y=y)
                h1 = t["dep_h1"].format(d=nombre)
                ent = t["dep_entradilla"].format(k=k, d=nombre, c=cod, y=y)
                desc = t["dep_desc"].format(k=k, d=nombre, c=cod, y=y)
            else:
                titulo = t["dep_titulo"].format(s=nombre, y0=y0, y1=y1)
                h1 = t["dep_h1"].format(s=nombre)
                ent = t["dep_entradilla"].format(k=k, s=nombre, y0=y0, y1=y1)
                desc = t["dep_desc"].format(k=k, s=nombre, y0=y0, y1=y1)
            contenido = (f'<div class="cabeza-pagina"><div class="migas"><a href="../index.html">{e(t["migas_raiz"])}</a> › {e(nombre)}</div>'
                         f'<h1>{e(h1)}</h1><p class="entradilla">{e(ent)}</p></div>'
                         f'<section class="seccion"><h2>{e(t["dep_lista"].format(s=nombre))}</h2><div class="tarjeta"><ul class="lista-analisis">{li}</ul></div></section>')
            destino = sitio / carpeta / sl
            destino.mkdir(parents=True, exist_ok=True)
            (destino / "index.html").write_text(construir.pagina(h1, desc[:160], contenido, "../../../", titulo_completo=titulo[:70], loc=loc,
                                                                 indice=carpeta), encoding="utf-8")
            n_idx += 1
        li = "".join(f'<li><a href="{e(sl)}/index.html">{e(nombre)}</a> <span class="peq">({e(t["n_comunas"].format(k=len(items)))})</span></li>'
                     for (cod, nombre, sl), items in sorted(grupos.items(), key=lambda kv: kv[0][1]))
        n = len(pub)
        fmt = dict(n=idiomas.numero(n, 0, loc), y=y, y0=y0, y1=y1)
        contenido = (f'<div class="cabeza-pagina"><div class="migas">{e(t["migas_raiz"])}</div><h1>{e(t["idx_h1"])}</h1>'
                     f'<p class="entradilla">{e(t["idx_entradilla"].format(**fmt))}</p></div>'
                     f'<section class="seccion"><h2>{e(t["pais_lista"])}</h2><div class="tarjeta"><ul class="lista-analisis">{li}</ul></div></section>')
        destino = sitio / carpeta
        destino.mkdir(parents=True, exist_ok=True)
        (destino / "index.html").write_text(construir.pagina(t["idx_h1"], t["idx_desc"].format(**fmt)[:160], contenido, "../../",
                                                             titulo_completo=t["idx_titulo"].format(**fmt), loc=loc, indice=carpeta), encoding="utf-8")
        n_idx += 1
    return n_idx
