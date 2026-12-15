"""Rendimiento por TIPO de página (municipio, provincia, comunidad…), a partir de datos que cargas tú:
  - data/visitas.csv  (visitas o clics de Search Console por página)
  - data/demanda.csv  (consultas de Search Console: impresiones y clics)
No inventa nada: sin datos, cada tipo sale con 0 y «ganador» = None.

Regla de «multiplicar lo que funciona» (la usa el radar, e1):
  un tipo es GANADOR si tiene ≥ MIN_PAGINAS publicadas, ≥ MIN_VISITAS visitas en total y su media de visitas por
  página supera en ≥ 25 % la media de todas las páginas publicadas. El radar multiplica la prioridad de sus temas por
  «factor» (entre 1 y 3). El panel y el robot leen este mismo cálculo.
"""
from __future__ import annotations

MIN_PAGINAS = 3
MIN_VISITAS = 20
NOMBRES = {"vivienda_municipio": "Precio de la vivienda por municipio",
           "vivienda_provincia": "Precio de la vivienda por provincia",
           "vivienda_ccaa": "Precio de la vivienda por comunidad autónoma"}


def calcular(temas: dict, publicadas_slugs: set[str], visitas_por_slug: dict[str, int],
             demanda_por_tema: dict[str, dict] | None = None, construidos: set[str] | None = None) -> dict:
    """temas: catálogo {id: tema}; demanda_por_tema: {tema_id: {impresiones, clics}}; construidos: slugs ya producidos."""
    demanda_por_tema = demanda_por_tema or {}
    construidos = construidos or set()
    tipos: dict[str, dict] = {}
    for t in temas.values():
        tp = t.get("tipo") or t.get("categoria") or "otro"
        e = tipos.setdefault(tp, {"tipo": tp, "nombre": NOMBRES.get(tp, tp.replace("_", " ")), "categoria": t.get("categoria"),
                                  "en_catalogo": 0, "construidas": 0, "publicadas": 0, "visitas": 0,
                                  "impresiones": 0, "clics": 0})
        e["en_catalogo"] += 1
        s = t.get("slug")
        if s in construidos or s in publicadas_slugs:
            e["construidas"] += 1
        if s in publicadas_slugs:
            e["publicadas"] += 1
            e["visitas"] += int(visitas_por_slug.get(s, 0))
        d = demanda_por_tema.get(t["id"]) or {}
        e["impresiones"] += int(d.get("impresiones", 0))
        e["clics"] += int(d.get("clics", 0))
    tot_pub = sum(e["publicadas"] for e in tipos.values())
    tot_vis = sum(e["visitas"] for e in tipos.values())
    media = tot_vis / tot_pub if tot_pub else 0.0
    for e in tipos.values():
        e["visitas_por_pagina"] = round(e["visitas"] / e["publicadas"], 2) if e["publicadas"] else 0.0
        e["ctr"] = round(100 * e["clics"] / e["impresiones"], 2) if e["impresiones"] else None
        e["pendientes_de_construir"] = e["en_catalogo"] - e["construidas"]
        gana = (e["publicadas"] >= MIN_PAGINAS and e["visitas"] >= MIN_VISITAS and media > 0
                and e["visitas_por_pagina"] >= 1.25 * media)
        e["ganador"] = bool(gana)
        e["factor"] = round(min(3.0, e["visitas_por_pagina"] / media), 2) if gana else 1.0
    orden = sorted(tipos.values(), key=lambda x: (-x["visitas_por_pagina"], -x["visitas"], x["tipo"]))
    ganadores = [e["tipo"] for e in orden if e["ganador"]]
    if not tot_vis:
        resumen = ("Aún no hay visitas cargadas (data/visitas.csv vacío), así que ningún tipo de página es ganador todavía. "
                   "En cuanto cargues los datos de Search Console, el radar dará más prioridad al tipo que mejor funcione.")
    elif not ganadores:
        resumen = (f"Hay {tot_vis} visitas cargadas, pero ningún tipo destaca aún (regla: ≥{MIN_PAGINAS} páginas, "
                   f"≥{MIN_VISITAS} visitas y ≥25 % por encima de la media de {media:.1f} visitas por página).")
    else:
        g = tipos[ganadores[0]]
        resumen = (f"«{g['nombre']}» funciona mejor: {g['visitas_por_pagina']} visitas por página frente a una media de "
                   f"{media:.1f}. El radar multiplica por {g['factor']} la prioridad de sus temas.")
        if g["pendientes_de_construir"] == 0:
            resumen += (" Ya están construidas todas las del catálogo; para hacer más de ese estilo hacen falta tipos "
                        "nuevos de página (Claude los propone con tus datos de Search Console).")
    return {"tipos": orden, "ganadores": ganadores, "media_visitas_por_pagina": round(media, 2),
            "regla": f"Ganador: ≥{MIN_PAGINAS} páginas publicadas, ≥{MIN_VISITAS} visitas y ≥25 % sobre la media; factor = visitas por página / media (máx. 3).",
            "resumen": resumen}


def factores(rend: dict) -> dict[str, float]:
    return {e["tipo"]: e["factor"] for e in rend.get("tipos", []) if e.get("ganador")}
