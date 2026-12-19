"""Idiomas y países de las páginas de la fábrica (versión española + EE. UU., Alemania, Francia, Italia y Reino Unido).

Cada «localización» (loc) fija: idioma de la página (<html lang>), hreflang, formato de números y de fechas, moneda,
estructura de URL, textos fijos de la plantilla (menú, pie, cabeceras de sección) y reglas de control de calidad que
dependen del idioma (frase obligatoria de la nota de método, términos prohibidos, formato de las cifras del texto).
Los textos propios de cada calculadora van en fabrica/calculadoras/<id>/idiomas/<loc>.json.
"""
from __future__ import annotations

import re

LOCS = ("es", "en-us", "de", "fr", "it", "en-gb")
DEFECTO = "es"

# Estructura de URL (relativa a la raíz del sitio): es → /calculadoras/<slug>/ ; resto → /<prefijo>/<carpeta>/<slug>/
LOC = {
    "es": {
        "lang": "es", "hreflang": "es-ES", "og_locale": "es_ES", "js_locale": "es-ES", "pais": "España", "pais_codigo": "ES",
        "idioma_nombre": "Español", "moneda": "EUR", "prefijo": "", "carpeta": "calculadoras",
        "sep_decimal": ",", "sep_miles": ".", "fecha": "%d/%m/%Y",
        "frase_nota": "Tu caso concreto puede variar.", "no_oficial": "no organismo oficial",
        "prohibidos": ["idealista", "fotocasa", "booking", "airbnb", "habitaclia", "pisos.com"],
    },
    "en-us": {
        "lang": "en-US", "hreflang": "en-US", "og_locale": "en_US", "js_locale": "en-US", "pais": "United States", "pais_codigo": "US",
        "idioma_nombre": "English", "moneda": "USD", "prefijo": "en-us", "carpeta": "calculators",
        "sep_decimal": ".", "sep_miles": ",", "fecha": "%m/%d/%Y",
        "frase_nota": "Your own situation may differ.", "no_oficial": "not an official body",
        "prohibidos": ["zillow", "redfin", "realtor.com", "trulia", "airbnb", "booking.com", "idealista"],
    },
    "en-gb": {
        "lang": "en-GB", "hreflang": "en-GB", "og_locale": "en_GB", "js_locale": "en-GB", "pais": "United Kingdom", "pais_codigo": "GB",
        "idioma_nombre": "English", "moneda": "GBP", "prefijo": "en-gb", "carpeta": "calculators",
        "sep_decimal": ".", "sep_miles": ",", "fecha": "%d/%m/%Y",
        "frase_nota": "Your own circumstances may differ.", "no_oficial": "not an official body",
        "prohibidos": ["rightmove", "zoopla", "onthemarket", "airbnb", "booking.com", "idealista"],
    },
    "de": {
        "lang": "de-DE", "hreflang": "de-DE", "og_locale": "de_DE", "js_locale": "de-DE", "pais": "Deutschland", "pais_codigo": "DE",
        "idioma_nombre": "Deutsch", "moneda": "EUR", "prefijo": "de", "carpeta": "rechner",
        "sep_decimal": ",", "sep_miles": ".", "fecha": "%d.%m.%Y",
        "frase_nota": "Ihr konkreter Fall kann abweichen.", "no_oficial": "keine amtliche Stelle",
        "prohibidos": ["immobilienscout24", "immowelt", "immonet", "ebay-kleinanzeigen", "airbnb", "booking.com", "idealista"],
    },
    "fr": {
        "lang": "fr-FR", "hreflang": "fr-FR", "og_locale": "fr_FR", "js_locale": "fr-FR", "pais": "France", "pais_codigo": "FR",
        "idioma_nombre": "Français", "moneda": "EUR", "prefijo": "fr", "carpeta": "calculateurs",
        "sep_decimal": ",", "sep_miles": " ", "fecha": "%d/%m/%Y",
        "frase_nota": "Votre situation personnelle peut différer.", "no_oficial": "pas un organisme officiel",
        "prohibidos": ["seloger", "leboncoin", "logic-immo", "bienici", "airbnb", "booking.com", "idealista"],
    },
    "it": {
        "lang": "it-IT", "hreflang": "it-IT", "og_locale": "it_IT", "js_locale": "it-IT", "pais": "Italia", "pais_codigo": "IT",
        "idioma_nombre": "Italiano", "moneda": "EUR", "prefijo": "it", "carpeta": "calcolatori",
        "sep_decimal": ",", "sep_miles": ".", "fecha": "%d/%m/%Y",
        "frase_nota": "Il tuo caso concreto può essere diverso.", "no_oficial": "non un ente ufficiale",
        "prohibidos": ["immobiliare.it", "casa.it", "subito.it", "idealista", "airbnb", "booking.com"],
    },
}

# Textos fijos de la plantilla de página y de la cabecera/pie, por idioma
CHROME = {
    "es": {
        "inicio": "Inicio", "calculadoras": "Calculadoras", "como_se_calcula": "Cómo se calcula", "fuentes": "Fuentes",
        "como_calculamos": "Cómo calculamos", "relacionadas": "Páginas relacionadas", "todas": "Todas las calculadoras de Cifra Útil",
        "saltar": "Saltar al contenido", "nav_aria": "Secciones", "tema_aria": "Cambiar tema claro u oscuro", "tema_title": "Tema claro / oscuro",
        "idiomas_aria": "Idioma y país", "legal": "Aviso legal", "privacidad": "Privacidad",
        "pie_texto": "Esta web no está vinculada a ningún organismo público ni cuenta con su patrocinio o aprobación. Sin cookies y sin peticiones a otros servidores: todos los cálculos se hacen en tu navegador.",
        "pie_meta": "Datos actualizados por la fuente: {act} · Página generada: {gen}",
        "fuente_oficial": "fuente oficial", "fuente_cientifica": "publicación científica, no organismo oficial",
        "formula_comprobada": "Fórmula comprobada con {n} casos de prueba el {fecha}.", "enlace_fuente": "Enlace a la fuente",
        "pie_fuentes": "Cálculo comprobado automáticamente con casos de prueba resueltos de forma independiente. Texto redactado con ayuda de IA y revisado por el control de calidad automático (fuente, fórmula, cifras y originalidad).",
        "cookies_banner": "Este sitio no utiliza cookies propias ni de terceros.", "entendido": "Entendido",
        "idx_h1": "Calculadoras útiles: hipoteca, inversión, coche, gimnasio y vivienda",
    },
    "en-us": {
        "inicio": "Home", "vivienda": "Home values", "calculadoras": "Calculators", "como_se_calcula": "How it is calculated", "fuentes": "Sources",
        "como_calculamos": "", "relacionadas": "Related calculators", "todas": "All calculators (United States)",
        "saltar": "Skip to content", "nav_aria": "Sections", "tema_aria": "Switch light or dark theme", "tema_title": "Light / dark theme",
        "idiomas_aria": "Language and country", "legal": "Legal notice (Spanish)", "privacidad": "Privacy (Spanish)",
        "pie_texto": "This website is not affiliated with, sponsored by or endorsed by any public body. No cookies and no requests to other servers: every calculation runs in your browser.",
        "pie_meta": "Last checked: {act} · Page generated: {gen}",
        "fuente_oficial": "official source", "fuente_cientifica": "scientific publication, not an official body",
        "formula_comprobada": "Formula checked with {n} test cases on {fecha}.", "enlace_fuente": "Link to the source",
        "pie_fuentes": "Calculation verified automatically against independently solved test cases. Text drafted with AI assistance and reviewed by the automatic quality control (source, formula, figures and originality).",
        "cookies_banner": "This site does not use first-party or third-party cookies.", "entendido": "Got it",
        "lema": "Calculators with official sources for the United States", "citas": "Each page names its source and the formula it uses.", "idx_h1": "Free calculators for the United States: mortgage, investing, car and fitness",
    },
    "en-gb": {
        "inicio": "Home", "vivienda": "House prices", "calculadoras": "Calculators", "como_se_calcula": "How it is calculated", "fuentes": "Sources",
        "como_calculamos": "", "relacionadas": "Related calculators", "todas": "All calculators (United Kingdom)",
        "saltar": "Skip to content", "nav_aria": "Sections", "tema_aria": "Switch light or dark theme", "tema_title": "Light / dark theme",
        "idiomas_aria": "Language and country", "legal": "Legal notice (Spanish)", "privacidad": "Privacy (Spanish)",
        "pie_texto": "This website is not affiliated with, sponsored by or endorsed by any public body. No cookies and no requests to other servers: every calculation runs in your browser.",
        "pie_meta": "Last checked: {act} · Page generated: {gen}",
        "fuente_oficial": "official source", "fuente_cientifica": "scientific publication, not an official body",
        "formula_comprobada": "Formula checked with {n} test cases on {fecha}.", "enlace_fuente": "Link to the source",
        "pie_fuentes": "Calculation verified automatically against independently solved test cases. Text drafted with AI assistance and reviewed by the automatic quality control (source, formula, figures and originality).",
        "cookies_banner": "This site does not use first-party or third-party cookies.", "entendido": "Got it",
        "lema": "Calculators with official sources for the United Kingdom", "citas": "Each page names its source and the formula it uses.", "idx_h1": "Free calculators for the UK: mortgage, savings, car and fitness",
    },
    "de": {
        "inicio": "Start", "calculadoras": "Rechner", "como_se_calcula": "So wird gerechnet", "fuentes": "Quellen",
        "como_calculamos": "", "relacionadas": "Weitere Rechner", "todas": "Alle Rechner (Deutschland)",
        "saltar": "Zum Inhalt springen", "nav_aria": "Bereiche", "tema_aria": "Helles oder dunkles Design wählen", "tema_title": "Helles / dunkles Design",
        "idiomas_aria": "Sprache und Land", "legal": "Impressum und Rechtliches (spanisch)", "privacidad": "Datenschutz (spanisch)",
        "pie_texto": "Diese Website ist mit keiner öffentlichen Stelle verbunden und wird von keiner gefördert oder gebilligt. Keine Cookies und keine Anfragen an andere Server: Alle Berechnungen laufen in Ihrem Browser.",
        "pie_meta": "Quellen geprüft am: {act} · Seite erstellt: {gen}",
        "fuente_oficial": "amtliche Quelle", "fuente_cientifica": "wissenschaftliche Veröffentlichung, keine amtliche Stelle",
        "formula_comprobada": "Formel am {fecha} mit {n} Testfällen geprüft.", "enlace_fuente": "Link zur Quelle",
        "pie_fuentes": "Die Berechnung wird automatisch mit unabhängig gelösten Testfällen geprüft. Der Text wurde mit KI-Unterstützung verfasst und von der automatischen Qualitätskontrolle geprüft (Quelle, Formel, Zahlen und Originalität).",
        "cookies_banner": "Diese Website verwendet keine eigenen Cookies und keine Cookies Dritter.", "entendido": "Verstanden",
        "lema": "Rechner mit amtlichen Quellen für Deutschland", "citas": "Jede Seite nennt ihre Quelle und die verwendete Formel.", "idx_h1": "Kostenlose Rechner für Deutschland: Baufinanzierung, Geldanlage, Auto und Fitness",
    },
    "fr": {
        "inicio": "Accueil", "vivienda": "Prix immobilier", "calculadoras": "Calculateurs", "como_se_calcula": "Comment c'est calculé", "fuentes": "Sources",
        "como_calculamos": "", "relacionadas": "Autres calculateurs", "todas": "Tous les calculateurs (France)",
        "saltar": "Aller au contenu", "nav_aria": "Rubriques", "tema_aria": "Choisir le thème clair ou sombre", "tema_title": "Thème clair / sombre",
        "idiomas_aria": "Langue et pays", "legal": "Mentions légales (en espagnol)", "privacidad": "Confidentialité (en espagnol)",
        "pie_texto": "Ce site n'est lié à aucun organisme public et n'est ni parrainé ni approuvé par aucun. Pas de cookies et aucune requête vers d'autres serveurs : tous les calculs se font dans votre navigateur.",
        "pie_meta": "Sources vérifiées le : {act} · Page générée le : {gen}",
        "fuente_oficial": "source officielle", "fuente_cientifica": "publication scientifique, pas un organisme officiel",
        "formula_comprobada": "Formule vérifiée avec {n} cas de test le {fecha}.", "enlace_fuente": "Lien vers la source",
        "pie_fuentes": "Calcul vérifié automatiquement avec des cas de test résolus de façon indépendante. Texte rédigé avec l'aide d'une IA et relu par le contrôle qualité automatique (source, formule, chiffres et originalité).",
        "cookies_banner": "Ce site n'utilise aucun cookie, ni propre ni tiers.", "entendido": "Compris",
        "lema": "Calculateurs avec sources officielles pour la France", "citas": "Chaque page indique sa source et la formule utilisée.", "idx_h1": "Calculateurs gratuits pour la France : prêt immobilier, épargne, voiture et musculation",
    },
    "it": {
        "inicio": "Home", "calculadoras": "Calcolatori", "como_se_calcula": "Come si calcola", "fuentes": "Fonti",
        "como_calculamos": "", "relacionadas": "Altri calcolatori", "todas": "Tutti i calcolatori (Italia)",
        "saltar": "Vai al contenuto", "nav_aria": "Sezioni", "tema_aria": "Scegli il tema chiaro o scuro", "tema_title": "Tema chiaro / scuro",
        "idiomas_aria": "Lingua e paese", "legal": "Note legali (in spagnolo)", "privacidad": "Privacy (in spagnolo)",
        "pie_texto": "Questo sito non è collegato ad alcun ente pubblico e non è sponsorizzato né approvato da nessuno. Nessun cookie e nessuna richiesta ad altri server: tutti i calcoli avvengono nel tuo browser.",
        "pie_meta": "Fonti verificate il: {act} · Pagina generata il: {gen}",
        "fuente_oficial": "fonte ufficiale", "fuente_cientifica": "pubblicazione scientifica, non un ente ufficiale",
        "formula_comprobada": "Formula verificata con {n} casi di prova il {fecha}.", "enlace_fuente": "Link alla fonte",
        "pie_fuentes": "Calcolo verificato automaticamente con casi di prova risolti in modo indipendente. Testo redatto con l'aiuto di un'IA e controllato dal controllo qualità automatico (fonte, formula, cifre e originalità).",
        "cookies_banner": "Questo sito non utilizza cookie propri né di terze parti.", "entendido": "Ho capito",
        "lema": "Calcolatori con fonti ufficiali per l'Italia", "citas": "Ogni pagina indica la sua fonte e la formula usata.", "idx_h1": "Calcolatori gratuiti per l'Italia: mutuo, investimenti, auto e palestra",
    },
}

# Textos del índice de calculadoras de cada idioma (título SEO 50–60, descripción 140–160 caracteres)
INDICE = {
    "es": {"titulo": "Calculadoras útiles: hipoteca, interés compuesto y más",
           "desc": "Calculadoras gratuitas con fórmula y fuente explicadas: cuota de hipoteca, interés compuesto, sueldo para un coche, repetición máxima en el gimnasio y precio de una vivienda por zona.",
           "entradilla": "Calculadoras que funcionan en tu navegador, sin registro ni cookies. Cada una explica su fórmula, cita su fuente y se comprueba con casos de prueba antes de publicarse."},
    "en-us": {"titulo": "Free Calculators for the US: Mortgage, Investing & More",
              "desc": "Free calculators for the United States with the formula and an official source explained: mortgage payment, compound interest, income needed for a car and one-rep max in pounds or kilograms.",
              "entradilla": "Calculators that run in your browser, with no sign-up and no cookies. Each one explains its formula, links its source and is checked against test cases before it goes online."},
    "en-gb": {"titulo": "Free UK Calculators: Mortgage, Savings & More",
              "desc": "Free calculators for the United Kingdom with the formula and an official source explained: mortgage payment, compound interest, income needed for a car and one-rep max in kilograms or stone.",
              "entradilla": "Calculators that run in your browser, with no sign-up and no cookies. Each one explains its formula, links its source and is checked against test cases before it goes online."},
    "de": {"titulo": "Kostenlose Rechner für Deutschland: Kredit, Zinsen, Auto",
           "desc": "Kostenlose Rechner für Deutschland mit erklärter Formel und amtlicher Quelle: Hypothekenrate, Zinseszins, nötiges Einkommen für ein Auto und Maximalkraft (1RM) fürs Krafttraining.",
           "entradilla": "Rechner, die in Ihrem Browser laufen, ohne Anmeldung und ohne Cookies. Jeder erklärt seine Formel, nennt seine Quelle und wird vor der Veröffentlichung mit Testfällen geprüft."},
    "fr": {"titulo": "Calculateurs gratuits pour la France : prêt, épargne, auto",
           "desc": "Calculateurs gratuits pour la France, avec formule et source officielle expliquées : mensualité de prêt immobilier, intérêts composés, revenu pour une voiture et charge maximale (1RM).",
           "entradilla": "Des calculateurs qui fonctionnent dans votre navigateur, sans inscription ni cookies. Chacun explique sa formule, cite sa source et est vérifié avec des cas de test avant publication."},
    "it": {"titulo": "Calcolatori gratuiti per l'Italia: mutuo, interessi, auto",
           "desc": "Calcolatori gratuiti per l'Italia con formula e fonte ufficiale spiegate: rata del mutuo, interesse composto, reddito necessario per un'auto e massimale di ripetizione (1RM) in palestra.",
           "entradilla": "Calcolatori che funzionano nel tuo browser, senza registrazione e senza cookie. Ognuno spiega la sua formula, cita la fonte e viene verificato con casi di prova prima della pubblicazione."},
}


def loc_de(tema_o_codigo) -> str:
    """Código de localización de un tema (campo «idioma») o de un texto."""
    if isinstance(tema_o_codigo, dict):
        return tema_o_codigo.get("idioma") or DEFECTO
    return tema_o_codigo or DEFECTO


def info(loc: str) -> dict:
    return LOC[loc_de(loc)]


def chrome(loc: str) -> dict:
    return CHROME[loc_de(loc)]


def dir_indice(loc: str) -> str:
    """Carpeta del índice de calculadoras de un idioma, relativa a la raíz del sitio (sin barra final)."""
    i = LOC[loc_de(loc)]
    return f"{i['prefijo']}/{i['carpeta']}".strip("/")


def dir_pagina(loc: str, slug: str) -> str:
    return f"{dir_indice(loc)}/{slug}"


def profundidad(loc: str) -> int:
    """Niveles de carpeta de una página de calculadora: es → calculadoras/<slug>/ (2); resto → prefijo/carpeta/<slug>/ (3)."""
    return len(dir_pagina(loc, "x").split("/"))


def raiz_relativa(loc: str) -> str:
    return "../" * profundidad(loc)


def url_publica(base: str, loc: str, slug: str) -> str:
    return f"{base}/{dir_pagina(loc, slug)}/"


def fecha(iso: str, loc: str) -> str:
    """Fecha ISO en el formato del país (es 15/12/2026, en-us 12/15/2026, en-gb 15/12/2026, de 15.12.2026...)."""
    a, m, d = iso[:10].split("-")
    return info(loc)["fecha"].replace("%d", d).replace("%m", m).replace("%Y", a)


def numero(x: float, dec: int, loc: str) -> str:
    """Número con el formato del idioma (para los encargos): miles y decimal del país (en español, sin miles en 4 cifras)."""
    i = info(loc)
    ent, _, dc = f"{abs(x):.{dec}f}".partition(".")
    if not (loc_de(loc) == "es" and len(ent) <= 4):
        ent = re.sub(r"(?<=\d)(?=(\d{3})+$)", i["sep_miles"], ent)
    return ("-" if x < 0 else "") + ent + (i["sep_decimal"] + dc if dc else "")


def regex_numeros(loc: str) -> re.Pattern:
    """Patrón de los números tal como se escriben en el texto de cada idioma."""
    loc = loc_de(loc)
    if loc in ("en-us", "en-gb"):
        return re.compile(r"(?<![\w.,])[-+−]?\d{1,3}(?:,\d{3})+(?:\.\d+)?(?![\d])|(?<![\w.,])[-+−]?\d+(?:\.\d+)?(?![\d])")
    if loc == "fr":
        return re.compile(r"(?<![\w.,])[-+−]?\d{1,3}(?:[  ]\d{3})+(?:,\d+)?(?![\d])|(?<![\w.,])[-+−]?\d+(?:,\d+)?(?![\d])")
    return re.compile(r"(?<![\w.,])[-+−]?\d{1,3}(?:\.\d{3})+(?:,\d+)?(?![\d])|(?<![\w.,])[-+−]?\d+(?:,\d+)?(?![\d])")


def numeros_en_texto(texto: str, loc: str = DEFECTO) -> list[tuple[str, float, int]]:
    """(literal, valor, decimales) de cada número escrito en el formato del idioma."""
    i = info(loc)
    sm, sd = i["sep_miles"], i["sep_decimal"]
    out = []
    for m in regex_numeros(loc).finditer(texto):
        lit = m.group(0).replace("−", "-")
        limpio = re.sub(r"[  ]", "", lit) if sm == " " else lit.replace(sm, "")
        limpio = limpio.replace(sd, ".")
        dec = len(limpio.split(".")[1]) if "." in limpio else 0
        out.append((m.group(0), float(limpio), dec))
    return out


def prohibidos(loc: str) -> list[str]:
    return LOC[loc_de(loc)]["prohibidos"]


# Páginas de vivienda de otros países (Francia: DVF por commune; EE. UU.: valor mediano por condado): carpeta propia por país
CARPETA_VIVIENDA = {"fr": "prix-immobilier", "en-us": "home-values"}


def dir_vivienda(loc: str) -> str:
    """Carpeta de las páginas de vivienda de un país (p. ej. «fr/prix-immobilier»), relativa a la raíz del sitio."""
    l = loc_de(loc)
    return f"{LOC[l]['prefijo']}/{CARPETA_VIVIENDA[l]}".strip("/")


# Otros tipos de página de datos con carpeta propia (el tipo del tema decide la carpeta; todos son de categoría «vivienda»)
CARPETA_TIPO = {"alquiler_us_condado": "median-rent", "renta_us_condado": "median-income", "renta_es_municipio": "renta-media"}


def dir_tipo(tipo: str, loc: str) -> str:
    """Carpeta de un tipo con carpeta propia (p. ej. «en-us/median-rent»), relativa a la raíz del sitio."""
    l = loc_de(loc)
    return f"{LOC[l]['prefijo']}/{CARPETA_TIPO[tipo]}".strip("/")


def ruta_publicacion(categoria: str, slug: str, loc: str = DEFECTO, tipo: str | None = None) -> str:
    """Ruta dentro de sitio/ de la página: español «<categoria>/<slug>/», resto «<prefijo>/<carpeta>/<slug>/»
    (la vivienda de otros países va en su propia carpeta: fr/prix-immobilier, en-us/home-values; los tipos de CARPETA_TIPO, en la suya)."""
    if tipo in CARPETA_TIPO:
        return f"sitio/{dir_tipo(tipo, loc or DEFECTO)}/{slug}/index.html"
    if loc == DEFECTO or loc not in LOC:
        return f"sitio/{categoria}/{slug}/index.html"
    if categoria == "vivienda" and loc in CARPETA_VIVIENDA:
        return f"sitio/{dir_vivienda(loc)}/{slug}/index.html"
    return f"sitio/{dir_pagina(loc, slug)}/index.html"


def alternos_de(tema: dict, temas: dict, base: str) -> list[tuple[str, str]]:
    """Pares (hreflang, URL) de todas las versiones del mismo grupo (incluida la propia) y «x-default» (la española).
    Vacío si la página no tiene versiones en otros idiomas."""
    g = tema.get("grupo")
    if not g:
        return []
    hermanos = [t for t in temas.values() if t.get("grupo") == g]
    if len(hermanos) < 2:
        return []
    out = []
    for t in sorted(hermanos, key=lambda t: LOCS.index(t.get("idioma", DEFECTO))):
        l = t.get("idioma", DEFECTO)
        out.append((LOC[l]["hreflang"], url_publica(base, l, t["slug"])))
    es = next((t for t in hermanos if t.get("idioma", DEFECTO) == DEFECTO), hermanos[0])
    out.append(("x-default", url_publica(base, es.get("idioma", DEFECTO), es["slug"])))
    return out
