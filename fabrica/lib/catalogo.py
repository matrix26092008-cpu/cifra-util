"""Catálogo de temas que la fábrica puede producir.

- Vivienda de Francia (communes con DVF) y EE. UU. (condados con ACS): ver vivienda_intl.py.
- Vivienda: uno por comunidad autónoma con varias provincias, uno por provincia y uno por municipio con dato propio (>25.000 hab.), generados
  automáticamente desde data/territorio.json (códigos INE).
- Pensiones e impuestos: temas declarados a mano en fabrica/temas_manuales.json. Cada uno exige
  una fórmula verificada contra BOE/AEAT (fabrica/formulas_verificadas.json) y sus datos oficiales.
"""
from __future__ import annotations

import re

from fabrica_comun import FABRICA, RAIZ, leer_json, normaliza

PALABRAS_VIVIENDA = {"precio", "precios", "vivienda", "viviendas", "piso", "pisos", "casa", "casas", "m2", "metro",
                     "metros", "suelo", "solar", "solares", "terreno", "terrenos", "parcela", "tasacion", "tasado",
                     "valor", "inmobiliario", "comprar", "venta"}
# Nombres con los que se buscan algunas comunidades (además del oficial del INE)
ALIAS_CCAA = {"CA10": ["Comunidad Valenciana"], "CA16": ["Euskadi"], "CA09": ["Catalunya"]}
ARTICULOS = r"^(el|la|los|las|l|es|sa|a|o|os|as|els|les) "


def slug(s: str) -> str:
    return re.sub(r"-+", "-", normaliza(s).replace(" ", "-")).strip("-")


def nombre_para_slug(nombre: str) -> str:
    """«Palmas de Gran Canaria, Las» -> «Las Palmas de Gran Canaria»; «Alacant/Alicante» -> «Alicante»."""
    if "/" in nombre:
        partes = [x.strip() for x in nombre.split("/")]
        # Nombre más buscado en castellano (revisado a mano para los 15 nombres bilingües del INE)
        preferidos = {"Alicante", "Castellón", "Valencia", "Álava", "Alcoy", "Elche", "Jávea", "San Vicente del Raspeig",
                      "Villajoyosa", "Burriana", "Castellón de la Plana", "San Sebastián", "Pamplona", "Sagunto"}
        nombre = next((x for x in partes if x in preferidos), partes[-1])
    m = re.match(r"^(.*), (el|la|los|las|l'|les|els|es|sa|a|o|os|as)$", nombre.strip(), re.I)
    if m:
        art = m.group(2)[0].upper() + m.group(2)[1:]
        nombre = f"{art}{'' if art.endswith(chr(39)) else ' '}{m.group(1)}"
    return nombre


def variantes_zona(nombre: str) -> set[str]:
    out = set()
    for parte in [nombre] + nombre.split("/"):
        n = normaliza(parte)
        if not n:
            continue
        out.add(n)
        out.add(re.sub(ARTICULOS, "", n))
        m = re.match(r"^(.*) (el|la|los|las|l|a|o|os|as)$", n)  # "palmas las" -> "las palmas"
        if m:
            out.add(f"{m.group(2)} {m.group(1)}")
            out.add(m.group(1))
    return {x for x in out if len(x) >= 3}


def catalogo() -> dict[str, dict]:
    te = leer_json(RAIZ / "data" / "territorio.json")
    zonas = {z["id"]: z for z in te["zonas"]}
    temas = {}
    for z in te["zonas"]:
        if z["tipo"] != "provincia":
            continue
        nombre = z["nombre"]
        temas[f"viv-{z['id']}"] = {
            "id": f"viv-{z['id']}", "categoria": "vivienda", "tipo": "vivienda_provincia", "zona": z["id"],
            "nombre_zona": nombre, "slug": f"precio-vivienda-suelo-provincia-{slug(nombre_para_slug(nombre))}",
            "terminos_zona": sorted(variantes_zona(nombre)),
        }
    for z in te["zonas"]:
        # Comunidades con varias provincias (las uniprovinciales ya tienen su página de provincia con el mismo dato)
        if z["tipo"] != "ccaa" or len(z.get("provincias", [])) < 2:
            continue
        temas[f"viv-{z['id']}"] = {
            "id": f"viv-{z['id']}", "categoria": "vivienda", "tipo": "vivienda_ccaa", "zona": z["id"],
            "nombre_zona": z["nombre"],
            "slug": "precio-vivienda-comunidad-" + slug(z["nombre"]).replace("comunitat-valenciana", "valenciana"),
            "terminos_zona": sorted(set().union(*(variantes_zona(n) for n in [z["nombre"]] + ALIAS_CCAA.get(z["id"], [])))),
        }
    from collections import Counter
    repetidos = Counter(slug(nombre_para_slug(m["nombre"])) for m in te["tablas"]["poblacion"]["municipios"])
    for m in te["tablas"]["poblacion"]["municipios"]:
        prov = zonas[m["provincia"]]["nombre"]
        sm = slug(nombre_para_slug(m["nombre"]))
        temas[f"viv-M{m['codigo']}"] = {
            "id": f"viv-M{m['codigo']}", "categoria": "vivienda", "tipo": "vivienda_municipio", "zona": f"M{m['codigo']}",
            "nombre_zona": m["nombre"], "provincia": m["provincia"], "nombre_provincia": prov,
            "slug": f"precio-vivienda-municipio-{sm}" + (f"-{slug(prov)}" if repetidos[sm] > 1 else ""),
            "terminos_zona": sorted(variantes_zona(m["nombre"])),
            "poblacion": (m.get("poblacion") or {}).get("valor"),
        }
    for t in leer_json(FABRICA / "temas_manuales.json", {"temas": []})["temas"]:
        temas[t["id"]] = dict(t, terminos_zona=[])
    # Vivienda de otros países: communes de Francia (DVF 2025) y condados de EE. UU. (Census ACS), solo con dato propio
    import vivienda_intl
    temas.update(vivienda_intl.temas_intl())
    return temas


def asignar_tema(consulta: str, temas: dict[str, dict]) -> str | None:
    """Tema al que corresponde una consulta de búsqueda, o None si no encaja en ninguno."""
    c = " " + normaliza(consulta) + " "
    palabras = set(c.split())
    # 1) temas manuales (pensiones, impuestos): todas las palabras de alguna frase clave
    mejor, largo = None, 0
    for t in temas.values():
        for frase in t.get("palabras_clave", []):
            ws = normaliza(frase).split()
            if ws and all(w in palabras for w in ws) and len(" ".join(ws)) > largo:
                mejor, largo = t["id"], len(" ".join(ws))
    if mejor:
        return mejor
    # 2) vivienda: término de vivienda + nombre de zona (gana la coincidencia más larga; municipio si empata)
    if not palabras & PALABRAS_VIVIENDA:
        return None
    for t in temas.values():
        if t["categoria"] != "vivienda":
            continue
        for v in t["terminos_zona"]:
            if f" {v} " in c:
                # Municipio si empata, salvo que la consulta diga «provincia» (o «comunidad»)
                prefiere_muni = "provincia" not in palabras and "comunidad" not in palabras
                l = len(v) + (0.5 if (t["tipo"] == "vivienda_municipio") == prefiere_muni else 0)
                if t["tipo"] == "vivienda_ccaa":
                    l += 0.25 if "comunidad" in palabras else -0.25
                if l > largo:
                    mejor, largo = t["id"], l
    return mejor
