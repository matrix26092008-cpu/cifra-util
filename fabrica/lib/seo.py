"""SEO mecánico de las páginas de la fábrica (sin IA): <title>, meta description, Open Graph, canonical y JSON-LD.

- Título único de 50 a 60 caracteres (contando « · Cifra Útil» si se añade) con la consulta principal al principio.
- Meta description única de 140 a 160 caracteres con las cifras oficiales de la propia página.
- JSON-LD veraz: BreadcrumbList siempre; WebApplication solo en herramientas; FAQPage nunca sin preguntas visibles.
Los límites salen de fabrica/config.json → robot.seo; el robot (estación 6) los vuelve a comprobar.
"""
from __future__ import annotations

import html
import json

from catalogo import nombre_para_slug
from fabrica_comun import fmt_num

MARCA = " · Cifra Útil"


def _num(x: float, d: int = 0) -> str:
    return fmt_num(x, d)


def _elige(candidatos: list[str], lo: int, hi: int, ideal: int) -> str:
    dentro = [c for c in candidatos if lo <= len(c) <= hi]
    if dentro:
        return min(dentro, key=lambda c: (abs(len(c) - ideal), candidatos.index(c)))
    return min(candidatos, key=lambda c: (max(lo - len(c), len(c) - hi), candidatos.index(c)))


def nombre_visible(ficha: dict) -> str:
    return nombre_para_slug(ficha["nombre"])


def h1_descriptivo(ficha: dict, maximo: int = 70) -> str:
    """Titular H1 que dice qué hay en la página (sin cifras salvo el año): consulta principal + contenido."""
    n = nombre_visible(ficha)
    y = ficha["periodo"][:4]
    if ficha.get("es_ccaa"):
        cands = [f"Precio de la vivienda en {n} por provincias ({y}) y calculadora",
                 f"Precio de la vivienda en {n} por provincias y calculadora",
                 f"Precio de la vivienda en {n} ({y}) y calculadora",
                 f"Precio del m² en {n} y calculadora"]
    elif ficha.get("es_municipio"):
        cands = [f"Precio de la vivienda en {n} ({y}): m² y calculadora",
                 f"Precio de la vivienda en {n}: m² y calculadora",
                 f"Precio del m² en {n} y calculadora",
                 f"Precio del m² en {n}"]
    else:
        cands = [f"Precio de la vivienda en la provincia de {n} ({y}) y calculadora",
                 f"Precio de la vivienda en la provincia de {n} y calculadora",
                 f"Precio del m² en la provincia de {n} y calculadora",
                 f"Precio del m² en la provincia de {n}"]
    return next((c for c in cands if len(c) <= maximo), cands[-1][:maximo])


def titulo_seo(ficha: dict, s: dict) -> str:
    """Consulta principal primero: «Precio vivienda <zona>»."""
    n = nombre_visible(ficha)
    v = _num(ficha["valor_tasado"]["valor"])
    p = ficha["periodo"]
    y, t = p[:4], f"{p[-1]}.º trim. {p[:4]}"
    zona = n if (ficha.get("es_municipio") or ficha.get("es_ccaa")) else f"provincia de {n}"
    zona_c = n if (ficha.get("es_municipio") or ficha.get("es_ccaa")) else f"provincia {n}"
    base = [f"Precio de la vivienda en {zona} ({t}): {v} €/m²",
            f"Precio de la vivienda en {zona}: {v} €/m² en {y}",
            f"Precio vivienda {zona}: {v} €/m² ({t})",
            f"Precio vivienda {zona} {y}: {v} €/m²",
            f"Precio vivienda {zona_c} {y}: {v} €/m²",
            f"Precio vivienda {zona_c}: {v} €/m²",
            f"Precio m² vivienda {zona_c}: {v} €"]
    calc = [f"Precio vivienda {zona} {y}: {v} €/m² y calculadora",
            f"Precio vivienda {zona_c} {y}: {v} €/m² y calculadora",
            f"Precio vivienda {zona}: {v} €/m² y calculadora",
            f"Precio vivienda {zona_c}: {v} €/m² y calculadora",
            f"Precio vivienda {zona_c} {y} y calculadora por m²",
            f"Calculadora precio vivienda {zona_c}: {v} €/m²"]
    lo, hi = s["min_titulo"], s["max_titulo"]
    con_calc = [c for c in calc + [b + MARCA for b in calc] if lo <= len(c) <= hi]
    if con_calc:  # primero los que dicen que hay calculadora
        return con_calc[0]
    cands = [b + MARCA for b in base] + base
    return _elige(cands, lo, hi, (lo + hi) // 2 + 2)


def _sube(x: float, que: str) -> str:
    return f"{'sube' if x > 0 else 'baja' if x < 0 else 'no cambia'}" + (f" un {_num(abs(x), 1)} %" if x else "") + f" {que}"


def descripcion_seo(ficha: dict, s: dict) -> str:
    n = nombre_visible(ficha)
    zona = n if (ficha.get("es_municipio") or ficha.get("es_ccaa")) else f"la provincia de {n}"
    v = _num(ficha["valor_tasado"]["valor"], 1)
    p = ficha["periodo"]
    tl = f"{p[-1]}.º trimestre de {p[:4]}"
    va = (ficha.get("var_anual") or {}).get("valor")
    de = (ficha.get("diferencia_espana_pct") or {}).get("valor")
    trozos_dif = ""
    if de is not None:
        trozos_dif = f"un {_num(abs(de), 1)} % {'por encima' if de >= 0 else 'por debajo'} de la media de España"
    bases = [f"Valor tasado medio de la vivienda libre en {zona} en el {tl}: {v} €/m²",
             f"Valor tasado de la vivienda en {zona} ({tl}): {v} €/m²",
             f"Vivienda en {zona}: {v} €/m² de valor tasado en el {tl}"]
    medios = []
    if va is not None and trozos_dif:
        medios += [f", {_sube(va, 'en un año')} y está {trozos_dif}.", f"; {trozos_dif}.", f", {_sube(va, 'en un año')}."]
    elif trozos_dif:
        medios += [f"; {trozos_dif}."]
    elif va is not None:
        medios += [f", {_sube(va, 'en un año')}."]
    medios.append(".")
    extras = [" Con calculadora por m².", " Calculadora por m² y evolución.", " Con calculadora por m² y datos oficiales.",
              "", " Datos oficiales del Ministerio de Vivienda.", " Evolución y suelo urbano.",
              " Datos oficiales, evolución y suelo urbano.", " Fuente: Ministerio de Vivienda.", " Datos oficiales."]
    cands = [b + m + e for b in bases for m in medios for e in extras]
    return _elige(cands, s["min_descripcion"], s["max_descripcion"], s["max_descripcion"] - 5)


def cabecera(url: str, titulo: str, descripcion: str, migas: list[tuple[str, str]], tipo: str = "articulo",
             app_categoria: str = "FinanceApplication", loc: str = "es", alternos: list[tuple[str, str]] | None = None) -> str:
    """<link rel=canonical>, Open Graph y JSON-LD (BreadcrumbList; WebApplication solo si tipo == «herramienta»)."""
    import idiomas
    e = html.escape
    inf = idiomas.info(loc)
    ld = [{"@context": "https://schema.org", "@type": "BreadcrumbList",
           "itemListElement": [{"@type": "ListItem", "position": i, "name": nombre, "item": u}
                               for i, (nombre, u) in enumerate(migas, 1)]}]
    if tipo == "herramienta":
        ld.append({"@context": "https://schema.org", "@type": "WebApplication", "name": titulo, "url": url,
                   "description": descripcion, "applicationCategory": app_categoria, "operatingSystem": "Web",
                   "inLanguage": inf["lang"], "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": inf["moneda"]}})
    js = "\n".join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False).replace("<", "\\u003c") + "</script>"
                   for x in ld)
    alt = "".join(f'<link rel="alternate" hreflang="{e(h)}" href="{e(u)}">\n' for h, u in (alternos or []))
    return (f'<link rel="canonical" href="{e(url)}">\n' + alt +
            f'<meta property="og:type" content="{"website" if tipo == "herramienta" else "article"}">\n'
            f'<meta property="og:locale" content="{inf["og_locale"]}">\n<meta property="og:site_name" content="Cifra Útil">\n'
            f'<meta property="og:title" content="{e(titulo)}">\n<meta property="og:description" content="{e(descripcion)}">\n'
            f'<meta property="og:url" content="{e(url)}">\n' + js + "\n")
