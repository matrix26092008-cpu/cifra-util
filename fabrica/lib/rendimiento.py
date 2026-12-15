"""Rendimiento por TIPO de página (municipio, provincia, comunidad…), a partir de datos que cargas tú:
  - data/visitas.csv  (visitas o clics de Search Console por página)
  - data/demanda.csv  (consultas de Search Console: impresiones y clics)
No inventa nada: sin datos, cada tipo sale con 0 y «ganador» = None.

Regla de «más de lo que gusta, menos de lo que no» (la usa el radar, e1, para TODOS los tipos):
  con ≥ MIN_VISITAS visitas cargadas en total, cada tipo con ≥ MIN_PAGINAS publicadas recibe un factor de prioridad
    factor = rendimiento × tendencia
    rendimiento = visitas por página del tipo / media de todas las páginas   (entre 0,33 y 3)
    tendencia   = (visitas últimos 14 días + 1) / (visitas de los 14 anteriores + 1)  (entre 0,5 y 2; 1 si hay < 10 visitas)
  y el factor final queda entre 0,25 y 4. > 1: se produce y rehace más de ese tipo; < 1: menos. «ganador» = factor ≥ 1,25.
  El panel y el robot leen este mismo cálculo.
"""
from __future__ import annotations

MIN_PAGINAS = 3
MIN_VISITAS = 20
NOMBRES = {"vivienda_municipio": "Precio de la vivienda por municipio",
           "vivienda_provincia": "Precio de la vivienda por provincia",
           "vivienda_ccaa": "Precio de la vivienda por comunidad autónoma"}


def _lim(x, a, b):
    return max(a, min(b, x))


def calcular(temas: dict, publicadas_slugs: set[str], visitas_por_slug: dict[str, int],
             demanda_por_tema: dict[str, dict] | None = None, construidos: set[str] | None = None,
             serie_por_slug: dict[str, dict[str, int]] | None = None, hoy: str | None = None) -> dict:
    """temas: catálogo {id: tema}; demanda_por_tema: {tema_id: {impresiones, clics}}; construidos: slugs ya producidos."""
    demanda_por_tema = demanda_por_tema or {}
    construidos = construidos or set()
    tipos: dict[str, dict] = {}
    for t in temas.values():
        tp = t.get("tipo") or t.get("categoria") or "otro"
        e = tipos.setdefault(tp, {"tipo": tp, "nombre": NOMBRES.get(tp, tp.replace("_", " ")), "categoria": t.get("categoria"),
                                  "en_catalogo": 0, "construidas": 0, "publicadas": 0, "visitas": 0,
                                  "impresiones": 0, "clics": 0, "visitas_14d": 0, "visitas_14d_antes": 0})
        e["en_catalogo"] += 1
        s = t.get("slug")
        if s in construidos or s in publicadas_slugs:
            e["construidas"] += 1
        if s in publicadas_slugs:
            e["publicadas"] += 1
            e["visitas"] += int(visitas_por_slug.get(s, 0))
            if serie_por_slug and hoy and s in serie_por_slug:
                import datetime as _dt
                h0 = _dt.date.fromisoformat(hoy)
                for fch, n in serie_por_slug[s].items():
                    dias = (h0 - _dt.date.fromisoformat(fch)).days
                    if 0 <= dias < 14:
                        e["visitas_14d"] += n
                    elif 14 <= dias < 28:
                        e["visitas_14d_antes"] += n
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
        cuenta = e["publicadas"] >= MIN_PAGINAS and tot_vis >= MIN_VISITAS and media > 0
        rec, ant = e["visitas_14d"], e["visitas_14d_antes"]
        e["tendencia"] = round(_lim((rec + 1) / (ant + 1), 0.5, 2.0), 2) if rec + ant >= 10 else 1.0
        e["factor"] = round(_lim(_lim(e["visitas_por_pagina"] / media, 0.33, 3.0) * e["tendencia"], 0.25, 4.0), 2) if cuenta else 1.0
        e["ganador"] = e["factor"] >= 1.25
        e["a_la_baja"] = e["factor"] <= 0.8
    orden = sorted(tipos.values(), key=lambda x: (-x["visitas_por_pagina"], -x["visitas"], x["tipo"]))
    ganadores = [e["tipo"] for e in orden if e["ganador"]]
    a_la_baja = [e["tipo"] for e in orden if e["a_la_baja"]]
    if not tot_vis:
        resumen = ("Aún no hay visitas cargadas (data/visitas.csv vacío), así que ningún tipo de página es ganador todavía. "
                   "En cuanto cargues los datos de Search Console, el radar dará más prioridad al tipo que mejor funcione.")
    elif not ganadores:
        resumen = (f"Hay {tot_vis} visitas cargadas, pero ningún tipo destaca aún (regla: ≥{MIN_PAGINAS} páginas, "
                   f"≥{MIN_VISITAS} visitas y ≥25 % por encima de la media de {media:.1f} visitas por página).")
    else:
        g = tipos[ganadores[0]]
        resumen = (f"«{g['nombre']}» funciona mejor: {g['visitas_por_pagina']} visitas por página frente a una media de "
                   f"{media:.1f} (tendencia ×{g['tendencia']}). El radar multiplica por {g['factor']} la prioridad de sus temas.")
        if a_la_baja:
            resumen += " Se produce menos de: " + ", ".join(tipos[t]["nombre"] for t in a_la_baja) + "."
        if g["pendientes_de_construir"] == 0:
            resumen += (" Ya están construidas todas las del catálogo; para hacer más de ese estilo hacen falta tipos "
                        "nuevos de página (Claude los propone con tus datos de Search Console).")
    return {"tipos": orden, "ganadores": ganadores, "a_la_baja": a_la_baja, "media_visitas_por_pagina": round(media, 2),
            "regla": f"Con ≥{MIN_VISITAS} visitas cargadas: factor = (visitas por página / media, 0,33–3) × tendencia 14 días (0,5–2), entre 0,25 y 4, para cada tipo con ≥{MIN_PAGINAS} páginas. >1 se produce más; <1 menos.",
            "resumen": resumen}


def factores(rend: dict) -> dict[str, float]:
    return {e["tipo"]: e["factor"] for e in rend.get("tipos", []) if e.get("factor", 1.0) != 1.0}
