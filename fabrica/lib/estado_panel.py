"""Completa el estado que lee el panel (fabrica/index.html): piezas con ficha y vista previa, topes de IA,
cola, siguiente tanda, avisos y dashboard. Solo LEE ficheros locales; no calcula nada que no esté en ellos.

Lo llama Espacio._guardar_estado cada vez que se escribe estado.json (y por tanto estado.js).

Entradas manuales (las rellenas tú; la fábrica nunca las escribe ni mide nada por su cuenta):
  data/publicadas.csv   slug,url,fecha_publicacion
  data/visitas.csv      fecha,url_o_slug,visitas,origen      (contador propio y anónimo de la web — scripts/leer_visitas.py —, o clics de Search Console)
Las filas inválidas (fecha mal formada, visitas no entera o negativa, URL que no sea https) se IGNORAN y
generan un aviso de tipo «error» con el número de línea.
"""
from __future__ import annotations

import csv
import datetime as dt
import hashlib
import html as _html
import os
import re
from pathlib import Path
from urllib.parse import urlparse

from catalogo import catalogo
from fabrica_comun import CATEGORIAS, FABRICA, RAIZ, ahora, hoy, leer_json
from seleccion import ESTADOS_QUE_CUENTAN, bloqueo, seleccionar

FUENTE_VISITAS = ("Contador propio de páginas vistas de la web, anónimo y sin cookies (lo descarga scripts/leer_visitas.py a "
                  "data/visitas.csv); también puedes añadir a mano clics de Search Console con otro origen.")
LOCS_PREFIJO = {"en-us": "en-us", "de": "de", "fr": "fr", "it": "it"}  # primer segmento de la URL → idioma/país
NOMBRE_LOC = {"es": "España · español", "en-us": "EE. UU. · inglés", "de": "Alemania · alemán", "fr": "Francia · francés",
              "it": "Italia · italiano"}
_CATALOGO = None


def catalogo_cache():
    global _CATALOGO
    if _CATALOGO is None:
        _CATALOGO = catalogo()
    return _CATALOGO


# ------------------------------------------------------------------ utilidades
def periodo_txt(p: str) -> str:
    if re.fullmatch(r"\d{4}-\d{2}", p or ""):
        m = ("enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre")
        return f"{m[int(p[5:]) - 1]} de {p[:4]}"
    return f"{p[-1]}.º trimestre de {p[:4]}"


def _de_periodo(p: str) -> str:
    """«del 2.º trimestre de 2026» o «de diciembre de 2025»."""
    return ("de " if re.fullmatch(r"\d{4}-\d{2}", p or "") else "del ") + periodo_txt(p)


def fecha_es(iso: str) -> str:
    a, m, d = iso[:10].split("-")
    return f"{d}/{m}/{a}"


def extracto(htm: str, n: int = 300) -> str:
    """Primeros ~n caracteres del texto visible del contenido principal de la página (sin HTML)."""
    m = re.search(r"<main\b.*?</main>", htm, re.S | re.I)
    cuerpo = m.group(0) if m else htm
    cuerpo = re.sub(r"<(script|style|svg|noscript|nav)\b.*?</\1>", " ", cuerpo, flags=re.S | re.I)
    cuerpo = re.sub(r'<div class="migas">.*?</div>', " ", cuerpo, flags=re.S)  # migas de pan: no aportan
    cuerpo = re.sub(r"<[^>]+>", " ", cuerpo)
    t = re.sub(r"\s+", " ", _html.unescape(cuerpo)).strip()
    if len(t) <= n:
        return t
    return t[:n].rsplit(" ", 1)[0].rstrip(",.;:") + "…"


def sha256_fichero(ruta: Path) -> str | None:
    return hashlib.sha256(ruta.read_bytes()).hexdigest() if ruta.exists() else None


def num_es(x: float, dec: int = 2) -> str:
    return f"{x:.{dec}f}".replace(".", ",")


def resumen_qc(cal: dict | None, p: dict) -> str:
    """Texto corto del resultado del control de calidad."""
    if p.get("estado") == "rechazada":
        return "Rechazada · " + (p.get("motivo") or "sin motivo registrado")
    if not cal:
        return "Pendiente de control de calidad"
    if cal.get("resultado") != "aprobada":
        return "Rechazada · " + (p.get("motivo") or "ver calidad.json")
    partes = ["Aprobada"]
    cv = cal.get("cifras_verificadas")
    if cv:
        partes.append(f"cifras {cv['ok']}/{cv['total']}")
    sim = cal.get("similitud_maxima")
    if sim:
        partes.append(f"texto único {num_es(sim['valor'])}")
    return " · ".join(partes)


def ficha_pieza(esp, p: dict, d: Path) -> dict:
    datos = leer_json(d / "datos.json", None)
    cal = leer_json(d / "calidad.json", None)
    brief = leer_json(d / "brief.json", None) or {}
    fuente = url = vigencia = ""
    if datos and datos.get("calculadora"):  # calculadora: fuente de su fórmula (no hay ficha de zona)
        c = datos["calculadora"]
        fuente = f"{c['fuente']} ({'fuente oficial' if c['tipo_fuente'] == 'oficial' else 'publicación científica, no organismo oficial'})"
        url = c["url_fuente"]
        vigencia = f"Fórmula comprobada con {len(c['casos_prueba'])} casos de prueba el {fecha_es(c['verificado_el'])}"
        if datos.get("periodo_datos"):
            vigencia += f" · datos {_de_periodo(datos['periodo_datos'])}"
    elif datos:
        f = datos["ficha"]
        textos = []
        for k in ("fuente_vt", "fuente_suelo_total", "fuente_suelo_tramo", "fuente_transacciones", "fuente_poblacion"):
            fu = f.get(k)
            t = f"{fu['organismo']} — {fu['operacion']}" if isinstance(fu, dict) else None
            if t and t not in textos:
                textos.append(t)
        fuente = "; ".join(textos)
        fv = f.get("fuente_vt") or {}
        url = fv.get("url_pagina") or ""
        vigencia = f"Datos {_de_periodo(f['periodo'])}"
        if fv.get("ultima_actualizacion_fuente"):
            vigencia += f" · actualizados por la fuente el {fecha_es(fv['ultima_actualizacion_fuente'])}"
    return {"tema": brief.get("titulo_provisional") or p.get("titulo") or "", "fuente": fuente, "url_fuente": url,
            "vigencia": vigencia, "qc": resumen_qc(cal, p)}


def pieza_panel(esp, p: dict) -> dict:
    d = esp.trabajo / (p.get("lote") or "") / p["id"]
    pag = d / "index.html"
    vp = {"extracto": "", "ruta": None}
    paquete = esp.listas / (p.get("slug") or "_") / "index.html"
    if p.get("estado") == "empaquetada" and paquete.exists():
        pag = paquete  # la copia que se publica (versionada en git), idéntica a la de la web
    if pag.exists():
        vp["extracto"] = extracto(pag.read_text(encoding="utf-8"))
        vp["ruta"] = Path(os.path.relpath(pag, FABRICA)).as_posix()
    out = {k: p.get(k) for k in ("id", "slug", "titulo", "categoria", "estacion", "estado", "motivo", "lote", "idioma", "pais")}
    out["idioma"] = p.get("idioma") or "es"
    out["pais"] = p.get("pais") or "ES"
    out["fecha_qc"] = p.get("fecha_qc")
    # Robot inspector: semáforo y lista de comprobaciones (calidad.json de la estación 6)
    cal = leer_json(d / "calidad.json", None) or {}
    out["semaforo"] = p.get("semaforo") or cal.get("semaforo")
    out["comprobaciones"] = cal.get("lista") or []
    if p.get("estado") == "en_proceso" and p.get("estacion") == "e6":
        out["estado"] = "pendiente_revision"  # construida, esperando su turno con el robot
    elif p.get("estado") == "empaquetada" and p.get("slug") in _PUBLICADAS:
        out["estado"] = "publicada"
    out["ficha"] = ficha_pieza(esp, p, d)
    out["vista_previa"] = vp
    out["comentarios_usuario"] = p.get("comentarios_usuario") or []
    return out


# ------------------------------------------------------------------ cola y siguiente tanda
def titulo_tema(t: dict) -> str:
    if t.get("titulo_provisional"):
        return t["titulo_provisional"]
    if t.get("tipo") == "vivienda_municipio":
        return f"Precio de la vivienda en {t['nombre_zona']}"
    if t.get("tipo") == "vivienda_provincia":
        return f"Precio de la vivienda y del suelo en la provincia de {t['nombre_zona']}"
    if t.get("tipo") == "vivienda_ccaa":
        return f"Precio de la vivienda en la comunidad: {t['nombre_zona']}"
    return t.get("nombre_zona") or t["id"]


def cola_y_tanda(esp, reg: list[dict]):
    """Cola = temas devueltos por ti (primero) + temas del radar del lote actual aún sin producir ni bloqueados."""
    temas = catalogo_cache()
    ocupados = {r["tema"] for r in reg if r["estado"] in ESTADOS_QUE_CUENTAN}
    devueltos = [c for c in leer_json(esp.cola_p, []) if c.get("tema") in temas]
    cand = [{"tema": c["tema"], "categoria": temas[c["tema"]]["categoria"], "devuelto": True} for c in devueltos]
    lote = esp.lote_actual()
    radar = leer_json(esp.trabajo / lote / "radar.json", None) if lote else None
    vistos = {c["tema"] for c in cand}
    for t in (radar or {}).get("temas", []):
        if t["tema"] in temas and t["tema"] not in vistos:
            cand.append({"tema": t["tema"], "categoria": t["categoria"], "devuelto": False})
            vistos.add(t["tema"])
    cand = [c for c in cand if c["tema"] not in ocupados and not bloqueo(temas[c["tema"]])]
    titulo_dev = {c["tema"]: c.get("titulo") for c in devueltos}
    cola = [{"tema": c["tema"], "categoria": c["categoria"],
             "titulo": (titulo_dev.get(c["tema"]) if c["devuelto"] else None) or titulo_tema(temas[c["tema"]])} for c in cand]
    # Siguiente tanda: lo que el selector elegiría con los topes del día (si hoy ya no hay cupo, mañana)
    cfg = esp.config
    hoy_d = dt.date.fromisoformat(hoy())
    tanda = {"fecha": None, "piezas": 0, "tareas_ia_estimadas": 0}
    for fecha in (hoy_d, hoy_d + dt.timedelta(days=1)):
        elegidos, _ = seleccionar(cand, reg, cfg["max_paginas_dia"], cfg["max_fraccion_categoria"], fecha.isoformat(), temas)
        if elegidos:
            devuelta = {c["tema"]: c for c in devueltos}
            ia = 0
            for c in elegidos:
                slug = temas[c["tema"]]["slug"]
                huella = sha256_fichero(esp.redaccion / f"{slug}.md")
                if huella is None or huella in devuelta.get(c["tema"], {}).get("textos_devueltos", []):
                    ia += 1  # sin texto reutilizable: hará falta un encargo de redacción (una tarea de IA)
            tanda = {"fecha": fecha.isoformat(), "piezas": len(elegidos), "tareas_ia_estimadas": ia}
            break
    return cola[:30], tanda


# ------------------------------------------------------------------ CSV manuales
def leer_csv(ruta: Path, columnas: tuple[str, ...]):
    """(filas [(línea, {col: valor})], errores [texto]). Fichero ausente o vacío = normal."""
    rel = f"data/{ruta.name}"
    if not ruta.exists():
        return [], []
    filas, errores = [], []
    with open(ruta, encoding="utf-8-sig", newline="") as f:
        r = csv.reader(f)
        cab = next(r, None)
        if not cab:
            return [], []
        cab = [c.strip().lower() for c in cab]
        faltan = [c for c in columnas if c not in cab]
        if faltan:
            return [], [f"{rel}: faltan columnas en la cabecera ({', '.join(faltan)}); se ignora el fichero entero"]
        pos = {c: cab.index(c) for c in columnas}
        for fila in r:
            if not any(x.strip() for x in fila):
                continue
            if len(fila) <= max(pos.values()):
                errores.append(f"{rel} línea {r.line_num}: faltan columnas; fila ignorada")
                continue
            filas.append((r.line_num, {c: fila[i].strip() for c, i in pos.items()}))
    return filas, errores


def fecha_valida(s: str) -> bool:
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", s):
        return False
    try:
        dt.date.fromisoformat(s)
        return True
    except ValueError:
        return False


def es_https(s: str) -> bool:
    u = urlparse(s)
    return u.scheme == "https" and bool(u.netloc) and " " not in s


def url_normal(s: str) -> str:
    u = urlparse(s)
    path = re.sub(r"/index\.html?$", "", u.path).rstrip("/")
    return f"{u.netloc.lower()}{path}"


def loc_de_ruta(valor: str) -> str | None:
    """Idioma/país por el primer segmento de la ruta (/en-us/…, /de/…, /fr/…, /it/…; el resto de rutas son «es»).
    Un slug suelto no dice nada (None)."""
    if "://" in valor:
        valor = urlparse(valor).path or "/"
    if not valor.startswith("/"):
        return None
    seg = valor.strip("/").split("/")[0]
    return LOCS_PREFIJO.get(seg, "es")


def cargar_publicadas(esp):
    filas, errores = leer_csv(esp.publicadas_p, ("slug", "url", "fecha_publicacion"))
    ok = []
    for n, f in filas:
        rel = f"data/{esp.publicadas_p.name} línea {n}"
        if not f["slug"] or not re.fullmatch(r"[a-z0-9][a-z0-9-]*", f["slug"]):
            errores.append(f"{rel}: slug vacío o inválido «{f['slug']}»; fila ignorada")
        elif not es_https(f["url"]):
            errores.append(f"{rel}: la URL debe ser https «{f['url']}»; fila ignorada")
        elif not fecha_valida(f["fecha_publicacion"]):
            errores.append(f"{rel}: fecha mal formada «{f['fecha_publicacion']}» (se espera AAAA-MM-DD); fila ignorada")
        else:
            ok.append(f)
    return ok, errores


def cargar_visitas(esp):
    filas, errores = leer_csv(esp.visitas_p, ("fecha", "url_o_slug", "visitas", "origen"))
    ok = []
    for n, f in filas:
        rel = f"data/{esp.visitas_p.name} línea {n}"
        v = f["url_o_slug"]
        if not fecha_valida(f["fecha"]):
            errores.append(f"{rel}: fecha mal formada «{f['fecha']}» (se espera AAAA-MM-DD); fila ignorada")
        elif not re.fullmatch(r"\d+", f["visitas"]):
            errores.append(f"{rel}: visitas debe ser un entero ≥ 0, no «{f['visitas']}»; fila ignorada")
        elif not v:
            errores.append(f"{rel}: url_o_slug vacío; fila ignorada")
        elif "://" in v and not es_https(v):
            errores.append(f"{rel}: la URL debe ser https «{v}»; fila ignorada")
        elif "://" not in v and not re.fullmatch(r"/?[A-Za-z0-9][A-Za-z0-9._/%~-]*|/", v):
            errores.append(f"{rel}: url_o_slug no es una URL https ni un slug «{v}»; fila ignorada")
        else:
            ok.append(dict(f, visitas=int(f["visitas"])))
    return ok, errores


# ------------------------------------------------------------------ dashboard
def serie_webs(publicadas: list[dict], h: dt.date) -> list[dict]:
    por_dia = {}
    for p in publicadas:
        f = (p.get("fecha_publicacion") or "")[:10]
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}", f):
            por_dia[f] = por_dia.get(f, 0) + 1
    if not por_dia:
        return []
    d, fin, total, out = dt.date.fromisoformat(min(por_dia)) - dt.timedelta(days=1), h, 0, []
    while d <= fin:
        k = d.isoformat()
        total += por_dia.get(k, 0)
        out.append({"fecha": k, "nuevas": por_dia.get(k, 0), "total": total})
        d += dt.timedelta(days=1)
    return out


def rendimiento_tipos(temas, publicadas, paginas, reg, serie=None):
    """Rendimiento por tipo de página (lib/rendimiento.py): mismo cálculo que usa el radar para priorizar."""
    import rendimiento
    from catalogo import asignar_tema
    vis = {}
    for e in paginas.values():
        if e.get("slug"):
            vis[e["slug"]] = vis.get(e["slug"], 0) + e["visitas"]
    dem = {}
    try:
        import csv
        with open(RAIZ / "data" / "demanda.csv", encoding="utf-8-sig", newline="") as fh:
            for fila in csv.DictReader(fh):
                c = (fila.get("consulta") or fila.get("Consultas principales") or "").strip()
                t = asignar_tema(c, temas) if c else None
                if not t:
                    continue
                d = dem.setdefault(t, {"impresiones": 0, "clics": 0})
                for k, alt in (("impresiones", "Impresiones"), ("clics", "Clics")):
                    v = (fila.get(k) or fila.get(alt) or "0").replace(".", "").strip() or "0"
                    d[k] += int(v) if v.isdigit() else 0
    except FileNotFoundError:
        pass
    return rendimiento.calcular(temas, {p["slug"] for p in publicadas}, vis, dem, {r["slug"] for r in reg if r.get("slug")},
                                serie_por_slug=serie, hoy=hoy())


def dashboard(esp, reg: list[dict]):
    temas = catalogo_cache()
    h = dt.date.fromisoformat(hoy())
    publicadas, err_p = cargar_publicadas(esp)
    visitas, err_v = cargar_visitas(esp)

    info = {t["slug"]: {"titulo": titulo_tema(t), "categoria": t["categoria"], "idioma": t.get("idioma") or "es"}
            for t in temas.values()}
    for r in reg:  # lo producido por la fábrica manda sobre el catálogo (título real de la pieza)
        info[r["slug"]] = {"titulo": r.get("titulo") or info.get(r["slug"], {}).get("titulo") or r["slug"],
                           "categoria": r.get("categoria") or info.get(r["slug"], {}).get("categoria"),
                           "idioma": r.get("idioma") or info.get(r["slug"], {}).get("idioma") or "es"}
    url_de = {p["slug"]: p["url"] for p in publicadas}
    por_url = {url_normal(p["url"]): p["slug"] for p in publicadas}

    def resolver(valor: str):
        """(clave, slug_conocido|None, url|None)"""
        if "://" in valor:
            n = url_normal(valor)
            if n in por_url:
                return por_url[n], por_url[n], valor
            for seg in reversed([s for s in urlparse(valor).path.split("/") if s and not s.startswith("index.")]):
                if seg in info or seg in url_de:
                    return seg, seg, valor
            return n, None, valor
        segs = [x for x in valor.split("/") if x and not x.startswith("index.")]
        if not segs:  # portada «/»
            return "/", None, None
        slug = segs[-1]
        if slug in info or slug in url_de:
            return slug, slug, None
        return (valor if valor.startswith("/") else slug), None, None  # p. ej. /calculadoras/ (índices, páginas sin ficha)

    creadas = [r for r in reg if r.get("aprobada_qc") or r["estado"] in ("aprobada", "empaquetada")]
    por_cat = {c: {"creadas": 0, "publicadas": 0, "visitas": 0} for c in CATEGORIAS}
    for r in creadas:
        if r.get("categoria") in por_cat:
            por_cat[r["categoria"]]["creadas"] += 1
    for p in publicadas:
        c = info.get(p["slug"], {}).get("categoria")
        if c in por_cat:
            por_cat[c]["publicadas"] += 1

    serie, paginas, serie_slug = {}, {}, {}
    por_idioma = {k: {"visitas": 0, "paginas": set()} for k in NOMBRE_LOC}
    total = v30 = 0
    ini30 = h - dt.timedelta(days=29)  # «30 días» = los últimos 30 días naturales incluyendo hoy
    for f in visitas:
        n = f["visitas"]
        total += n
        if ini30 <= dt.date.fromisoformat(f["fecha"]) <= h:
            v30 += n
        serie[f["fecha"]] = serie.get(f["fecha"], 0) + n
        clave, slug, url = resolver(f["url_o_slug"])
        if slug:
            serie_slug.setdefault(slug, {})
            serie_slug[slug][f["fecha"]] = serie_slug[slug].get(f["fecha"], 0) + n
        e = paginas.setdefault(clave, {"slug": slug or "", "visitas": 0, "url": ""})
        e["visitas"] += n
        e["url"] = url_de.get(slug) or e["url"] or url or ""
        c = info.get(slug, {}).get("categoria") if slug else None
        if c in por_cat:
            por_cat[c]["visitas"] += n
        loc = loc_de_ruta(f["url_o_slug"]) or (info.get(slug, {}).get("idioma") if slug else None) or "es"
        loc = loc if loc in por_idioma else "es"
        por_idioma[loc]["visitas"] += n
        por_idioma[loc]["paginas"].add(clave)
    top = sorted(paginas.items(), key=lambda kv: (-kv[1]["visitas"], kv[0]))[:10]
    top_paginas = [{"slug": e["slug"], "titulo": info.get(e["slug"], {}).get("titulo") or ("Portada" if clave == "/" else e["slug"] or clave),
                    "url": e["url"], "visitas": e["visitas"]} for clave, e in top]
    listas = sum(1 for x in esp.listas.iterdir() if x.is_dir()) if esp.listas.exists() else 0
    dec = [r.get("decision") for r in reg]
    dash = {
        "creadas": len(creadas),
        "aprobadas_por_ti": dec.count("aprobar"),
        "rechazadas_por_ti": dec.count("rechazar"),
        "cambios_pedidos": dec.count("cambios"),
        "listas_para_publicar": listas,
        "publicadas": len(publicadas),
        "visitas_total": total,
        "visitas_30d": v30,
        "por_categoria": por_cat,
        "por_idioma": [{"idioma": k, "nombre": NOMBRE_LOC[k], "visitas": v["visitas"], "paginas": len(v["paginas"])}
                       for k, v in por_idioma.items()],
        "serie_visitas": [{"fecha": k, "visitas": serie[k]} for k in sorted(serie)],
        # Webs en la web por día (data/publicadas.csv): nuevas ese día y total acumulado al acabar el día
        "serie_webs": serie_webs(publicadas, h),
        "top_paginas": top_paginas,
        "rendimiento": rendimiento_tipos(temas, publicadas, paginas, reg, serie_slug),
        "fuente_visitas": FUENTE_VISITAS,
        "actualizado": ahora(),
    }
    t = ahora()
    avisos = [{"tipo": "error", "texto": e, "fecha": t} for e in (err_p + err_v)[:30]]
    return dash, avisos


# ------------------------------------------------------------------ punto de entrada
_PUBLICADAS: set = set()


def publicacion(esp) -> dict:
    """Rampa, tope, pausa y últimas publicaciones reales (para las motos del panel)."""
    import despacho
    raiz = esp.datos.parent
    try:
        pl = despacho.plan(raiz, hoy(), esp.config, esp.registro_p)
    except SystemExit as e:
        pl = {"pausada": despacho.pausada(raiz), "escalones": [], "escalon_actual": None, "tope_hoy": None,
              "publicadas_hoy": None, "en_espera_tope": [], "bloqueadas": {"?": str(e)}}
    pubs, _ = cargar_publicadas(esp)
    info = {r["slug"]: r for r in esp.registro()}
    recientes = [{"slug": f["slug"], "url": f["url"], "fecha": f["fecha_publicacion"],
                  "titulo": (info.get(f["slug"]) or {}).get("titulo") or f["slug"],
                  "categoria": (info.get(f["slug"]) or {}).get("categoria")} for f in pubs[-50:]]
    por_dia = {}
    for f in pubs:
        por_dia[f["fecha_publicacion"]] = por_dia.get(f["fecha_publicacion"], 0) + 1
    record = max(por_dia.items(), key=lambda kv: (kv[1], kv[0]), default=(None, 0))
    return {"total": len(pubs), "por_dia": [{"fecha": k, "publicadas": por_dia[k]} for k in sorted(por_dia)],
            "record_dia": {"fecha": record[0], "publicadas": record[1]},
            "pausada": pl["pausada"], "escalones": pl["escalones"], "escalon_actual": pl["escalon_actual"],
            "tope_hoy": pl["tope_hoy"], "publicadas_hoy": pl["publicadas_hoy"],
            "en_espera_tope": len(pl["en_espera_tope"]), "bloqueadas": len(pl["bloqueadas"]), "recientes": recientes}


def completar(esp, est: dict) -> dict:
    """Rellena en `est` todo lo que el panel lee (se llama justo antes de escribir estado.json / estado.js)."""
    global _PUBLICADAS
    reg = esp.registro()
    piezas = esp.piezas_visibles()
    _PUBLICADAS = {f["slug"] for f in cargar_publicadas(esp)[0]}
    est["piezas"] = [pieza_panel(esp, p) for p in piezas]
    # Solo las ÁMBAR esperan tu OK (las verdes salen solas; las rojas no admiten decisión)
    est["ingresos_config"] = esp.config.get("ingresos")  # supuestos del titular para estimar ingresos
    _o = leer_json(RAIZ / "data" / "ordenes.json", {"ordenes": []})
    est["ordenes"] = (_o.get("ordenes") or [])[-30:]  # órdenes que diste al robot y qué se hizo con ellas
    est["esperando_ok"] = [p["id"] for p in piezas if p.get("estado") == "aprobada"
                           and (p.get("semaforo") == "ambar" or esp.config.get("aprobacion") == "manual")]
    est["publicacion"] = publicacion(esp)
    est["ia"] = esp.ia_conteo()
    est["cola"], est["siguiente_tanda"] = cola_y_tanda(esp, reg)
    est["dashboard"], derivados = dashboard(esp, reg)
    # avisos = persistentes (topes, errores de aprobaciones...) + los que se recalculan en cada pasada (CSV manuales)
    est["avisos"] = list(est.get("avisos_fijos", [])) + derivados
    return est
