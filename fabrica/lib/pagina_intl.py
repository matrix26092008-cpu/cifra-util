"""HTML de las páginas de Francia, EE. UU. (valor de la vivienda, alquiler y renta por condado) y renta de los municipios de España
(plantilla fabrica/plantillas/vivienda_intl.html) y de sus índices.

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
# Textos de las tres cifras por condado (la de valor de la vivienda es la primera que existió: sus textos no cambian)
METRICAS_TXT = {
    "home_value": {
        "tarjeta": "Median home value · {c}", "ud": "", "tabla": "B25077", "col_valor": "Median value",
        "mas_cara": "Highest-value county in the state", "mas_barata": "Lowest-value county in the state",
        "estado_tarjeta": "state median", "estado_graf": "state median", "pais_graf": "U.S. median",
        "nota": ("Median value of owner-occupied homes as reported by owners in the American Community Survey 5-year estimates ({y0}-{y1}), table B25077. "
                 "It is a survey estimate with a margin of error, not a sale price or an appraisal. {frase}"),
        "rel_depto": "Median home value by county in {s}", "rel_pais": "Median home value by county and state",
        "puesto_estado_est": "{s} ranks {p} of {de} states and D.C. by median home value (ACS 5-year)",
        "aria": "{c} compared with {s} (USD)",
    },
    "rent": {
        "tarjeta": "Median gross rent · {c}", "ud": " per month", "tabla": "B25064", "col_valor": "Median rent",
        "mas_cara": "Highest-rent county in the state", "mas_barata": "Lowest-rent county in the state",
        "estado_tarjeta": "state median", "estado_graf": "state median", "pais_graf": "U.S. median",
        "nota": ("Median gross rent (contract rent plus the estimated cost of basic utilities and fuels) of renter-occupied homes paying cash rent, "
                 "from the American Community Survey 5-year estimates ({y0}-{y1}), table B25064. It is a survey estimate with a margin of error, "
                 "not the asking rent of a listing or of a new lease. {frase}"),
        "rel_depto": "Median gross rent by county in {s}", "rel_pais": "Median gross rent by county and state",
        "puesto_estado_est": "{s} ranks {p} of {de} states and D.C. by median gross rent (ACS 5-year)",
        "aria": "Median gross rent: {c} compared with {s} and the U.S. (USD per month)",
    },
    "income": {
        "tarjeta": "Median household income · {c}", "ud": " per year", "tabla": "B19013", "col_valor": "Median income",
        "mas_cara": "Highest-income county in the state", "mas_barata": "Lowest-income county in the state",
        "estado_tarjeta": "state median", "estado_graf": "state median", "pais_graf": "U.S. median",
        "nota": ("Median household income in the past 12 months, in 2024 inflation-adjusted dollars, from the American Community Survey 5-year estimates "
                 "({y0}-{y1}), table B19013. It is a survey estimate with a margin of error, not the pay of one person or the income of a given household. {frase}"),
        "rel_depto": "Median household income by county in {s}", "rel_pais": "Median household income by county and state",
        "puesto_estado_est": "{s} ranks {p} of {de} states and D.C. by median household income (ACS 5-year)",
        "aria": "Median household income: {c} compared with {s} and the U.S. (USD per year)",
    },
}
TXT["en-us"]["vs_pais"] = "United States: ${v} ({p} {sentido})"


def _partes_us(f: dict) -> dict:
    loc, t = "en-us", TXT["en-us"]
    mt = METRICAS_TXT[VI.metrica(f)]
    c, s = f["nombre_condado"], f["nombre_estado"]
    fu = f["fuente_condados"]
    fe = f.get("fuente_estados")
    usd = lambda x: "$" + idiomas.numero(x, 0, loc)  # noqa: E731
    pie = f'{e(fu["cita"])}. ACS 5-year, table {mt["tabla"]} · file last updated by the source on {_f(loc, fu["ultima_actualizacion_fuente"])}.'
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
    if "valor_pais" in f:
        dp = f["dif_pais_pct"]
        lineas.append(e(t["vs_pais"].format(v=idiomas.numero(f["valor_pais"], 0, loc), p=idiomas.numero(abs(dp), 1, loc) + "%",
                                            sentido=t["sentido_up"] if dp > 0 else t["sentido_down"]) if dp else
                        f"United States: {usd(f['valor_pais'])} ({t['sentido_igual'].replace('the state', 'the U.S. median')})"))
    pe, pp = f["puesto_estado"], f["puesto_pais"]
    if pe["de"] > 1:
        lineas.append(e(t["puesto_estado"].format(p=pe["valor"], de=pe["de"], s=s)))
    lineas.append(e(t["puesto_pais"].format(p=idiomas.numero(pp["valor"], 0, loc), de=idiomas.numero(pp["de"], 0, loc))))
    tarjetas = [_tarjeta(mt["tarjeta"].format(c=c), usd(f["valor"]), mt["ud"], lineas, pie)]
    ps = f["puesto_del_estado"]
    tarjetas.append(_tarjeta(f"{s} · {mt['estado_tarjeta']}", usd(f["valor_estado"]), mt["ud"],
                             [e(mt["puesto_estado_est"].format(s=s, p=ps["valor"], de=ps["de"])),
                              e(f"90% margin of error: ±${idiomas.numero(f['margen_error_estado'], 0, loc)}") if f.get("margen_error_estado") else ""],
                             pie))
    filas_graf = [(c, f["valor"], usd(f["valor"]), "var(--serie-1)"), (s + f" ({mt['estado_graf']})", f["valor_estado"], usd(f["valor_estado"]), "var(--serie-2)")]
    if "valor_pais" in f:
        filas_graf.append((f"United States ({mt['pais_graf']})", f["valor_pais"], usd(f["valor_pais"]), "var(--serie-3, var(--serie-2))"))
    err = {0: (f["intervalo_bajo"], f["intervalo_alto"])} if f.get("margen_error_90") else None
    aria = (mt["aria"].format(c=c, s=s) if VI.metrica(f) != "home_value" else t["comparacion"].format(c=c, s=s) + " (USD)")
    grafico = _barras(filas_graf, aria, err)
    ref = [(mt["mas_cara"], f["condado_mas_caro"]["nombre"], f["condado_mas_caro"]["valor"], f["es_el_mas_caro"])]
    if f["arriba"]:
        ref.append((t["arriba"], f["arriba"]["nombre"], f["arriba"]["valor"], False))
    ref.append((t["esta"], f["nombre"], f["valor"], True))
    if f["abajo"]:
        ref.append((t["abajo"], f["abajo"]["nombre"], f["abajo"]["valor"], False))
    ref.append((mt["mas_barata"], f["condado_mas_barato"]["nombre"], f["condado_mas_barato"]["valor"], f["es_el_mas_barato"]))
    vistos, filas = set(), []
    for r, nom, val, res in ref:
        if (nom, val) in vistos:
            continue
        vistos.add((nom, val))
        filas.append((r, nom, usd(val), res))
    fuentes = _fuente_li(loc, fu, fu["organismo"], fu["operacion"], fu["tabla"], fu["cita"])
    if fe:
        fuentes += _fuente_li(loc, fe, fe["organismo"], fe["operacion"], fe["tabla"], fe["cita"])
    return {"tarjetas": "\n".join(tarjetas), "grafico": grafico, "tabla": _tabla(filas, dict(t, col_valor=mt["col_valor"])),
            "titulo_rank": t["ranking"].format(c=c, s=s), "fuentes": fuentes,
            "nota": mt["nota"].format(y0=f["anio_inicio"], y1=f["anio_fin"], frase=idiomas.info(loc)["frase_nota"]),
            "titulo_cifras": t["cifras"].format(n=f["nombre"]), "titulo_comp": t["comparacion"].format(c=c, s=s),
            "actualizado": fu["ultima_actualizacion_fuente"]}


# ------------------------------------------------------------------ España: renta de los hogares por municipio (INE)
TXT["es"] = {
    "migas_raiz": "Renta de los hogares por municipio", "relacionadas": "Páginas relacionadas", "fuentes": "Fuentes",
    "rel_depto": "Renta de los hogares en los municipios de la provincia de {d}", "rel_pais": "Renta de los hogares por municipio y provincia",
    "rel_comparador": "Comparador del precio del m² por provincia y municipio",
    "tarjeta_persona": "Renta neta media por persona · {n}", "tarjeta_hogar": "Renta neta media por hogar · {n}", "ud_anio": "€ al año",
    "vs_provincia": "Provincia de {d}: {v} € ({p} {sentido})", "vs_ccaa": "{c}: {v} € ({p} {sentido})", "vs_nacional": "España: {v} € ({p} {sentido})",
    "sentido_up": "por encima", "sentido_down": "por debajo", "sentido_igual": "igual",
    "puesto_provincia": "Puesto {p} de {de} municipios de la provincia con dato", "puesto_espana": "Puesto {p} de {de} municipios de España con dato",
    "puesto_prov_prov": "La provincia ocupa el puesto {p} de {de} provincias",
    "tarjeta_otros": "Otras medidas de renta · {n}", "otros_bruta_persona": "Renta bruta media por persona: {v} €",
    "otros_bruta_hogar": "Renta bruta media por hogar: {v} €", "otros_media_uc": "Media de la renta por unidad de consumo: {v} €",
    "otros_mediana_uc": "Mediana de la renta por unidad de consumo: {v} €", "mediana_vs_media": "La mediana por unidad de consumo está un {p} % {sentido} de la media",
    "comparacion": "{n} frente a su provincia ({d}), su comunidad y España", "ranking": "Dónde se sitúa {n} en la provincia de {d}",
    "cifras": "Las cifras de {n}", "col_ref": "Referencia", "col_comm": "Municipio", "col_valor": "Renta neta media por persona",
    "mas_cara": "Municipio de mayor renta de la provincia", "arriba": "Justo por encima", "esta": "Este municipio", "abajo": "Justo por debajo",
    "mas_barata": "Municipio de menor renta de la provincia",
    "graf_municipio": "{n}", "graf_provincia": "Provincia de {d}", "graf_ccaa": "{c}", "graf_espana": "España", "graf_persona": "por persona", "graf_hogar": "por hogar",
    "nota": ("Renta neta media de las personas y los hogares residentes en el municipio, calculada por el INE con registros administrativos tributarios "
             "(no es una encuesta) para el año {y}. «Por persona» reparte la renta entre todos los residentes y «por hogar», entre los hogares. "
             "El INE oculta los datos de las unidades más pequeñas por secreto estadístico. {frase}"),
    "ayuda": ("Diferencias calculadas aquí con las cifras publicadas: (valor ÷ valor de referencia − 1) × 100. Texto redactado con ayuda de una IA a partir de estos datos "
              "y revisado por el control de calidad automático (fuente, fecha, cifras y originalidad)."),
    "fuente_item": ("<strong>{org}</strong> — {op}. {tabla}. <a href=\"{url}\" rel=\"noopener noreferrer\">Tabla</a> · "
                    "<a href=\"{url_pagina}\" rel=\"noopener noreferrer\">Página de la estadística</a> · "
                    "<a href=\"{lic}\" rel=\"noopener noreferrer\">Aviso legal</a>. Tabla actualizada por la fuente el {act}; descargada el {desc}. <em>{cita}</em>."),
    "idx_h1": "Renta de los hogares por municipio y provincia en España", "idx_entradilla": (
        "{n} municipios con su renta neta media por persona y por hogar ({y}, Atlas de distribución de renta de los hogares del INE), agrupados por provincia. "
        "Cada página compara el municipio con su provincia, su comunidad y España, e indica su fuente oficial y su fecha."),
    "idx_titulo": "Renta media de los hogares por municipio en España ({y})",
    "idx_desc": "{n} páginas con la renta neta media por persona y por hogar de los municipios de España ({y}, INE), comparadas con la provincia, la comunidad y el total nacional.",
    "dep_titulo": "Renta media de los hogares en {d}: municipios ({y})",
    "dep_h1": "Renta media de los hogares en los municipios de {d}", "dep_entradilla": (
        "Renta neta media por persona y por hogar de {k} municipios de la provincia de {d} ({y}, INE), cada uno con su puesto en la provincia y su comparación con España."),
    "dep_desc": "Renta neta media por persona y por hogar de {k} municipios de la provincia de {d} en {y} (Atlas de renta del INE), con puesto y comparación con la provincia y España.",
    "dep_lista": "Municipios de {s}", "pais_lista": "Provincias", "n_comunas": "{k} municipios",
}


def _num_es(x, d=0):
    return idiomas.numero(x, d, "es")


def _pct_es(x):
    return _num_es(abs(x), 1) + " %"


def _partes_es(f: dict) -> dict:
    loc, t = "es", TXT["es"]
    n, dep, ccaa, y = f["nombre"], f["nombre_provincia"], f["nombre_ccaa"], f["periodo"]
    fm, ft = f["fuente_municipios"], f["fuente_territorios"]
    sent = lambda p: t["sentido_up"] if p > 0 else t["sentido_down"]  # noqa: E731
    pie = f'{e(fm["cita"])}. Renta del año {e(y)} · tabla actualizada por la fuente el {_f(loc, fm["ultima_actualizacion_fuente"])}.'
    tarjetas = []
    for k, clave in (("neta_persona", "tarjeta_persona"), ("neta_hogar", "tarjeta_hogar")):
        x = f["indicadores"][k]
        lineas = []
        for ref, etiqueta, val, dif in (("vs_provincia", dep, x["valor_provincia"], x["dif_provincia_pct"]), ("vs_ccaa", ccaa, x["valor_ccaa"], x["dif_ccaa_pct"]),
                                        ("vs_nacional", "", x["valor_nacional"], x["dif_nacional_pct"])):
            if dif:
                lineas.append(e(t[ref].format(d=etiqueta, c=etiqueta, v=_num_es(val), p=_pct_es(dif), sentido=sent(dif))))
            else:
                lineas.append(e(t[ref].format(d=etiqueta, c=etiqueta, v=_num_es(val), p="", sentido=t["sentido_igual"]).replace("( ", "(")))
        lineas.append(e(t["puesto_provincia"].format(p=_num_es(x["puesto_provincia"]["valor"]), de=_num_es(x["puesto_provincia"]["de"]))))
        lineas.append(e(t["puesto_espana"].format(p=_num_es(x["puesto_espana"]["valor"]), de=_num_es(x["puesto_espana"]["de"]))))
        if k == "neta_persona":
            pp = x["puesto_de_la_provincia"]
            lineas.append(e(t["puesto_prov_prov"].format(p=pp["valor"], de=pp["de"])))
        tarjetas.append(_tarjeta(t[clave].format(n=n), _num_es(x["valor"]), " " + t["ud_anio"], lineas, pie))
    otros = f.get("otros") or {}
    lineas = [e(t["otros_" + k].format(v=_num_es(otros[k]))) for k in ("bruta_persona", "bruta_hogar", "media_uc", "mediana_uc") if k in otros]
    if f.get("mediana_vs_media_pct") is not None:
        lineas.append(e(t["mediana_vs_media"].format(p=_num_es(abs(f["mediana_vs_media_pct"]), 1), sentido=t["sentido_up"] if f["mediana_vs_media_pct"] > 0 else t["sentido_down"])))
    if lineas:
        tarjetas.append(_tarjeta(t["tarjeta_otros"].format(n=n), _num_es(otros["mediana_uc"]) if "mediana_uc" in otros else "",
                                 " € al año (mediana por unidad de consumo)" if "mediana_uc" in otros else "", lineas, pie))
    xp, xh = f["indicadores"]["neta_persona"], f["indicadores"]["neta_hogar"]
    filas_graf = []
    for lab, etiqueta in (("persona", t["graf_persona"]), ("hogar", t["graf_hogar"])):
        x = xp if lab == "persona" else xh
        for nombre, v, col in ((n, x["valor"], "var(--serie-1)"), (t["graf_provincia"].format(d=dep), x["valor_provincia"], "var(--serie-2)"),
                               (ccaa, x["valor_ccaa"], "var(--serie-3, var(--serie-2))"), (t["graf_espana"], x["valor_nacional"], "var(--serie-4, var(--serie-2))")):
            filas_graf.append((f"{nombre} · {etiqueta}", v, f"{_num_es(v)} €", col))
    grafico = _barras(filas_graf, f"{t['comparacion'].format(n=n, d=dep)} (€ al año)")
    ref = [(t["mas_cara"], xp["mas_alta"]["nombre"], xp["mas_alta"]["valor"], xp["es_la_mas_alta"])]
    if xp["arriba"]:
        ref.append((t["arriba"], xp["arriba"]["nombre"], xp["arriba"]["valor"], False))
    ref.append((t["esta"], n, xp["valor"], True))
    if xp["abajo"]:
        ref.append((t["abajo"], xp["abajo"]["nombre"], xp["abajo"]["valor"], False))
    ref.append((t["mas_barata"], xp["mas_baja"]["nombre"], xp["mas_baja"]["valor"], xp["es_la_mas_baja"]))
    vistos, filas = set(), []
    for r, nom, val, res in ref:
        if (nom, val) in vistos:
            continue
        vistos.add((nom, val))
        filas.append((r, nom, f"{_num_es(val)} €", res))
    fuentes = "".join("<li>" + t["fuente_item"].format(org=e(fu["organismo"]), op=e(fu["operacion"]), tabla=e(fu["tabla"]), url=e(fu["url"]),
                                                       url_pagina=e(fu["url_pagina"]), lic=e(fu["licencia"]), act=_f(loc, fu.get("ultima_actualizacion_fuente")),
                                                       desc=_f(loc, fu["fecha_descarga"]), cita=e(fu["cita"])) + "</li>" for fu in (fm, ft))
    return {"tarjetas": "\n".join(tarjetas), "grafico": grafico, "tabla": _tabla(filas, t), "titulo_rank": t["ranking"].format(n=n, d=dep),
            "fuentes": fuentes, "nota": t["nota"].format(y=y, frase=idiomas.info(loc)["frase_nota"]),
            "titulo_cifras": t["cifras"].format(n=n), "titulo_comp": t["comparacion"].format(n=n, d=dep),
            "actualizado": fm["ultima_actualizacion_fuente"]}


# ------------------------------------------------------------------ página
def textos_de(tipo: str) -> dict:
    """Textos fijos de las páginas de un tipo (los del idioma, con los propios de alquiler/renta por encima)."""
    loc = VI.LOC_DE_TIPO[tipo]
    t = dict(TXT[loc])
    if tipo in VI.METRICAS_US:
        mt = METRICAS_TXT[VI.METRICAS_US[tipo]["metrica"]]
        t.update(rel_depto=mt["rel_depto"], rel_pais=mt["rel_pais"], **TXT_IDX_US[VI.METRICAS_US[tipo]["metrica"]])
    return t


TXT_IDX_US = {
    "rent": {
        "migas_raiz": "Median rent in the United States", "idx_h1": "Median gross rent by county in the United States",
        "idx_entradilla": ("{n} counties with their median gross rent (ACS {y0}-{y1}), grouped by state. Each page compares the county with its state "
                           "and the U.S. median, and names its official source and date."),
        "idx_titulo": "Median Gross Rent by County and State (ACS {y0}-{y1})",
        "idx_desc": "{n} pages with the median gross rent of U.S. counties from the Census Bureau ACS {y0}-{y1}, each compared with its state and the U.S. and ranked.",
        "dep_titulo": "Median Gross Rent by County in {s} (ACS {y0}-{y1})", "dep_h1": "Median gross rent by county in {s}",
        "dep_entradilla": "Median gross rent in {k} counties of {s} (ACS {y0}-{y1}), each one with its rank in the state and its comparison with the state and U.S. medians.",
        "dep_desc": "Median gross rent in {k} counties of {s} from the Census Bureau ACS {y0}-{y1}: rent, margin of error, rank in the state and comparison with the state and U.S. medians.",
        "dep_lista": "Counties in {s}", "pais_lista": "States", "n_comunas": "{k} counties",
    },
    "income": {
        "migas_raiz": "Median income in the United States", "idx_h1": "Median household income by county in the United States",
        "idx_entradilla": ("{n} counties with their median household income (ACS {y0}-{y1}), grouped by state. Each page compares the county with its state "
                           "and the U.S. median, and names its official source and date."),
        "idx_titulo": "Median Household Income by County and State (ACS {y0}-{y1})",
        "idx_desc": "{n} pages with the median household income of U.S. counties from the Census Bureau ACS {y0}-{y1}, each compared with its state and the U.S. and ranked.",
        "dep_titulo": "Median Household Income by County in {s} (ACS {y0}-{y1})", "dep_h1": "Median household income by county in {s}",
        "dep_entradilla": "Median household income in {k} counties of {s} (ACS {y0}-{y1}), each one with its rank in the state and its comparison with the state and U.S. medians.",
        "dep_desc": "Median household income in {k} counties of {s} from the Census Bureau ACS {y0}-{y1}: income, margin of error, rank in the state and comparison with the state and U.S. medians.",
        "dep_lista": "Counties in {s}", "pais_lista": "States", "n_comunas": "{k} counties",
    },
}


def carpeta_de(tipo: str) -> str:
    """Carpeta (relativa a la raíz del sitio, sin barra final) de las páginas de un tipo: fr/prix-immobilier, en-us/median-rent, renta-media..."""
    import idiomas as I
    return I.dir_tipo(tipo, VI.LOC_DE_TIPO[tipo]) if tipo in I.CARPETA_TIPO else I.dir_vivienda(VI.LOC_DE_TIPO[tipo])


def grupo_de(tema: dict) -> tuple[str, str, str]:
    """(código, nombre, slug del índice) del département / estado / provincia de una página."""
    tipo = tema["tipo"]
    if tipo == VI.TIPO_FR:
        return tema["departamento"], tema["nombre_departamento"], VI.slug_indice_depto(tema["departamento"], tema["nombre_departamento"])
    if tipo == VI.TIPO_RME:
        return tema["provincia"], tema["nombre_provincia"], VI.slug_indice_provincia(tema["provincia"], tema["nombre_provincia"])
    return tema["estado"], tema["nombre_estado"], VI.slug_indice_estado(tema["nombre_estado"])


MARCA_HERMANAS = "<!--hermanas-->"


def construir_pagina(tema: dict, f: dict, meta: dict, cuerpo_html: str, construir, base: str) -> str:
    """Página completa. `construir` = scripts/construir.py (plantilla común del sitio); `base` = URL base del sitio."""
    import seo
    loc = tema["idioma"]
    tipo = tema["tipo"]
    t = textos_de(tipo)
    p = _partes_fr(f) if loc == "fr" else _partes_es(f) if loc == "es" else _partes_us(f)
    carpeta = carpeta_de(tipo)
    cod_grupo, nom_grupo, grupo = grupo_de(tema)
    nombre_corto = f["nombre"] if loc in ("fr", "es") else f["nombre_condado"]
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
    raiz = "../" * (len(carpeta.split("/")) + 1)
    return construir.pagina(meta["h1"], desc, contenido, raiz, actualizado=_f(loc, p["actualizado"]), head_extra=cab,
                            titulo_completo=titulo_seo, loc=loc, indice=carpeta)


def construir_cfg_seo() -> dict:
    from fabrica_comun import leer_json
    return leer_json(FABRICA / "config.json")["robot"]["seo"]


# ------------------------------------------------------------------ enlaces entre las páginas de un mismo condado (alquiler, renta, valor de la vivienda)
TEXTO_HERMANA = {
    VI.TIPO_US: "Median home value in {n}", VI.TIPO_ALQ: "Median gross rent in {n}", VI.TIPO_REN: "Median household income in {n}",
}


_INDICE_TEMAS: dict = {}


def _indice_temas(temas: dict) -> dict:
    """{slug: tema} y {(tipo, zona): tema} de los tipos de condado (se construye una vez por catálogo)."""
    if _INDICE_TEMAS.get("id") != id(temas):
        _INDICE_TEMAS.clear()
        _INDICE_TEMAS.update(id=id(temas), por_slug={t["slug"]: t for t in temas.values() if t.get("tipo") in TEXTO_HERMANA},
                             por_zona={(t["tipo"], t["zona"]): t for t in temas.values() if t.get("tipo") in TEXTO_HERMANA})
    return _INDICE_TEMAS


def enlazar_hermanas(texto: str, f: dict, fabrica: list[dict], temas: dict) -> str:
    """Añade a «Related pages» los enlaces a las otras páginas del mismo condado que SÍ están en el sitio (nunca enlaza una que no exista)."""
    if MARCA_HERMANAS not in texto:
        return texto
    ix = _indice_temas(temas)
    t = ix["por_slug"].get(f["slug"])
    if not t:
        return texto.replace(MARCA_HERMANAS, "", 1)
    publicadas = {x["slug"] for x in fabrica}
    extra = ""
    for tipo, plantilla in TEXTO_HERMANA.items():
        otro = ix["por_zona"].get((tipo, t["zona"]))
        if tipo != t["tipo"] and otro and otro["slug"] in publicadas:
            extra += f'<li><a href="../../{carpeta_de(tipo).split("/")[-1]}/{e(otro["slug"])}/index.html">{e(plantilla.format(n=otro["nombre_zona"]))}</a></li>'
    return texto.replace(MARCA_HERMANAS, extra, 1)


# ------------------------------------------------------------------ índices (los usa scripts/construir.py)
def indices(fabrica: list[dict], temas: dict, construir, base: str, sitio) -> int:
    """Índice por país y por département/estado/provincia con SOLO las páginas que están en el sitio. Devuelve cuántos índices escribe."""
    por_slug = {t["slug"]: t for t in temas.values() if t.get("tipo") in VI.TIPOS}
    n_idx = 0
    for tipo in VI.TIPOS:
        loc = VI.LOC_DE_TIPO[tipo]
        t = textos_de(tipo)
        pub = [(por_slug[f["slug"]], f) for f in fabrica if f["slug"] in por_slug and por_slug[f["slug"]]["tipo"] == tipo]
        if not pub:
            continue
        carpeta = carpeta_de(tipo)
        prof = len(carpeta.split("/"))
        grupos: dict[tuple, list] = {}
        for tt, f in pub:
            grupos.setdefault(grupo_de(tt), []).append((tt, f))
        if tipo == VI.TIPO_FR:
            y0 = y1 = ""
            y = VI.cargar_fr()["periodo"]
        elif tipo == VI.TIPO_RME:
            y0 = y1 = ""
            y = VI.cargar_renta_es()["periodo"]
        else:
            y0, y1, y = 2020, 2024, ""
        for (cod, nombre, sl), items in grupos.items():
            items.sort(key=lambda x: x[0]["nombre_zona"])
            li = "".join(f'<li><a href="../{e(f["slug"])}/index.html">{e(tt["nombre_zona"])}</a></li>' for tt, f in items)
            k = len(items)
            fmt = dict(k=k, d=nombre, c=cod, y=y, s=nombre, y0=y0, y1=y1)
            titulo, h1, ent, desc = (t["dep_titulo"].format(**fmt), t["dep_h1"].format(**fmt), t["dep_entradilla"].format(**fmt), t["dep_desc"].format(**fmt))
            contenido = (f'<div class="cabeza-pagina"><div class="migas"><a href="../index.html">{e(t["migas_raiz"])}</a> › {e(nombre)}</div>'
                         f'<h1>{e(h1)}</h1><p class="entradilla">{e(ent)}</p></div>'
                         f'<section class="seccion"><h2>{e(t["dep_lista"].format(s=nombre))}</h2><div class="tarjeta"><ul class="lista-analisis">{li}</ul></div></section>')
            destino = sitio / carpeta / sl
            destino.mkdir(parents=True, exist_ok=True)
            (destino / "index.html").write_text(construir.pagina(h1, desc[:160], contenido, "../" * (prof + 1), titulo_completo=titulo[:70], loc=loc,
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
        (destino / "index.html").write_text(construir.pagina(t["idx_h1"], t["idx_desc"].format(**fmt)[:160], contenido, "../" * prof,
                                                             titulo_completo=t["idx_titulo"].format(**fmt), loc=loc, indice=carpeta), encoding="utf-8")
        n_idx += 1
    return n_idx
