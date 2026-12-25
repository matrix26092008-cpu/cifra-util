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
LOCS_PREFIJO = {"en-us": "en-us", "de": "de", "fr": "fr", "it": "it", "en-gb": "en-gb"}  # primer segmento de la URL → idioma/país
NOMBRE_LOC = {"es": "España · español", "en-us": "EE. UU. · inglés", "de": "Alemania · alemán", "fr": "Francia · francés",
              "it": "Italia · italiano", "en-gb": "Reino Unido · inglés"}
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
    solo = esp.config.get("solo_categorias")
    if solo:  # decisión del titular (19/12/2026): el panel muestra solo calculadoras
        cand = [c for c in cand if c["categoria"] in solo]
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
    """Idioma/país por el primer segmento de la ruta (/en-us/…, /en-gb/…, /de/…, /fr/…, /it/…; el resto de rutas son «es»).
    Un slug suelto no dice nada (None)."""
    if "://" in valor:
        valor = urlparse(valor).path or "/"
    if not valor.startswith("/"):
        return None
    seg = valor.strip("/").split("/")[0]
    return LOCS_PREFIJO.get(seg, "es")


CAT_SOLO = ("calculadoras", "pensiones", "impuestos")
_SOLO = None  # (slugs permitidos, prefijos de URL permitidos) cuando el titular pide ver solo calculadoras


def _permitida(valor: str) -> bool:
    if _SOLO is None:
        return True
    slugs, prefijos = _SOLO
    v = valor.split("://", 1)[-1]
    v = "/" + v.split("/", 1)[1] if "://" in valor and "/" in v else valor
    return any(v.startswith(px) for px in prefijos) or v.strip("/").split("/")[-1] in slugs


def cargar_publicadas(esp):
    filas, errores = leer_csv(esp.publicadas_p, ("slug", "url", "fecha_publicacion"))
    if _SOLO is not None:
        filas = [(n, f) for n, f in filas if f.get("slug") in _SOLO[0] or _permitida(f.get("url", ""))]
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
    if _SOLO is not None:
        filas = [(n, f) for n, f in filas if _permitida(f.get("url_o_slug", ""))]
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
        "visitas_paises": visitas_paises(h),
        "actualizado": ahora(),
    }
    t = ahora()
    avisos = [{"tipo": "error", "texto": e, "fecha": t} for e in (err_p + err_v)[:30]]
    return dash, avisos


# ------------------------------------------------------------------ visitas por país (últimos 7 días)
NOMBRES_PAIS = {
    "ES": "España", "MX": "México", "AR": "Argentina", "CO": "Colombia", "CL": "Chile", "PE": "Perú", "VE": "Venezuela",
    "EC": "Ecuador", "GT": "Guatemala", "CU": "Cuba", "BO": "Bolivia", "DO": "República Dominicana", "HN": "Honduras",
    "PY": "Paraguay", "SV": "El Salvador", "NI": "Nicaragua", "CR": "Costa Rica", "PA": "Panamá", "UY": "Uruguay",
    "PR": "Puerto Rico", "GQ": "Guinea Ecuatorial", "US": "Estados Unidos", "GB": "Reino Unido", "IE": "Irlanda",
    "CA": "Canadá", "AU": "Australia", "NZ": "Nueva Zelanda", "IN": "India", "ZA": "Sudáfrica", "PH": "Filipinas",
    "NG": "Nigeria", "SG": "Singapur", "DE": "Alemania", "AT": "Austria", "CH": "Suiza", "LI": "Liechtenstein",
    "LU": "Luxemburgo", "FR": "Francia", "BE": "Bélgica", "MC": "Mónaco", "SN": "Senegal", "CI": "Costa de Marfil",
    "MA": "Marruecos", "TN": "Túnez", "DZ": "Argelia", "IT": "Italia", "SM": "San Marino", "VA": "Ciudad del Vaticano",
    "PT": "Portugal", "BR": "Brasil", "NL": "Países Bajos", "SE": "Suecia", "NO": "Noruega", "DK": "Dinamarca",
    "FI": "Finlandia", "PL": "Polonia", "RO": "Rumanía", "RU": "Rusia", "UA": "Ucrania", "TR": "Turquía", "CN": "China",
    "JP": "Japón", "KR": "Corea del Sur", "ID": "Indonesia", "PK": "Pakistán", "BD": "Bangladés", "EG": "Egipto",
    "GR": "Grecia", "CZ": "Chequia", "HU": "Hungría", "AE": "Emiratos Árabes Unidos", "SA": "Arabia Saudí",
    "IL": "Israel", "XX": "Desconocido",
}
# Paleta ÚNICA país → color (la usan las placas de la escena, la leyenda y las estadísticas; fabrica/index.html la repite
# en PAL_PAIS y un test comprueba que coinciden). Clave = idioma/país de la web; «reserva» = idiomas nuevos.
PALETA_PAIS = {
    "es": {"pais": "ES", "nombre": "España", "color": "#e0302f"},
    "fr": {"pais": "FR", "nombre": "Francia", "color": "#2f6fe0"},
    "en-us": {"pais": "US", "nombre": "EE. UU.", "color": "#8a4fd6"},
    "de": {"pais": "DE", "nombre": "Alemania", "color": "#e6b800"},
    "it": {"pais": "IT", "nombre": "Italia", "color": "#1fa85a"},
    "en-gb": {"pais": "GB", "nombre": "Reino Unido", "color": "#d6336c"},
}
COLORES_RESERVA = ["#ee7a1c", "#17b3b3"]
COLOR_DESCONOCIDO = "#8a94a3"
FECHA_INICIO_PAISES = "2026-12-16"  # día en que empezó el contador por país (commit «Visitas por país»)


def resumen_plan(plan: dict | None) -> dict:
    """«Estadísticas → qué producir»: estilos de web ordenados por visitas POR PÁGINA (no en total), idiomas y acciones del plan.
    Sin visitas todavía (reparto nulo en todos), `sin_visitas` es True y el panel dice que se reparte por igual."""
    plan = plan or {}
    est = [e for e in (plan.get("estilos") or []) if isinstance(e, dict)]
    est.sort(key=lambda e: (-(e.get("visitas_por_pagina") or 0), -(e.get("visitas_7d") or 0), -(e.get("paginas") or 0), str(e.get("estilo"))))
    return {"regla": plan.get("regla") or "", "visitas_7d": plan.get("visitas_7d") or 0,
            "paginas_publicadas": plan.get("paginas_publicadas") or 0,
            "sin_visitas": not (plan.get("visitas_7d") or 0),
            "estilos": [{"estilo": str(e.get("estilo") or "").removeprefix("calc:"), "calculadora": str(e.get("estilo") or "").startswith("calc:"),
                         "paginas": e.get("paginas") or 0, "visitas_7d": e.get("visitas_7d") or 0,
                         "visitas_por_pagina": e.get("visitas_por_pagina") or 0, "crece": bool(e.get("crece")),
                         "reparto_pct": e.get("reparto_pct")} for e in est[:15]],
            "idiomas": [{"idioma": i.get("idioma"), "visitas_7d": i.get("visitas_7d") or 0, "paginas": i.get("paginas") or 0,
                         "lectores_por_pagina": i.get("lectores_por_pagina") or 0} for i in (plan.get("idiomas") or []) if isinstance(i, dict)],
            "acciones": (plan.get("acciones") or [])[:8]}


def visitas_paises(h: dt.date) -> dict:
    """Visitas de los últimos 7 días por país (data/visitas_paises.csv) y lo que el plan de producción
    (fabrica/plan_produccion.json, lo genera scripts/plan_produccion.py) va a fabricar a continuación."""
    import plan_produccion as PP
    filas, ini = {}, None
    for f in PP.leer_csv(RAIZ / "data" / "visitas_paises.csv"):
        fe, n = (f.get("fecha") or "").strip(), (f.get("visitas") or "").strip()
        if not fecha_valida(fe) or not n.isdigit():
            continue
        ini = fe if ini is None or fe < ini else ini
        d = (h - dt.date.fromisoformat(fe)).days
        if not (0 <= d < 7) or (fe, f.get("ruta")) in PP.PRUEBAS:
            continue
        pais = (f.get("pais") or "XX").strip().upper()
        pais = pais if re.fullmatch(r"[A-Z]{2}", pais) else "XX"
        filas[pais] = filas.get(pais, 0) + int(n)
    total = sum(filas.values())
    out = [{"pais": p, "nombre": NOMBRES_PAIS.get(p, p), "visitas": n,
            "idioma": PP.IDIOMA_DE_PAIS.get(p, "otros"), "pct": round(100 * n / total, 1) if total else 0}
           for p, n in sorted(filas.items(), key=lambda kv: (-kv[1], kv[0]))]
    plan = leer_json(FABRICA / "plan_produccion.json", None) or {}
    out_plan = resumen_plan(plan)
    return {"plan": out_plan, "desde": (h - dt.timedelta(days=6)).isoformat(), "hasta": h.isoformat(), "total_7d": total,
            "hay_datos": total > 0, "inicio_contador": ini or FECHA_INICIO_PAISES, "filas": out[:30],
            "con_pais_conocido": sum(f["visitas"] for f in out if f["pais"] != "XX"),
            "idiomas": plan.get("idiomas") or [], "acciones": (plan.get("acciones") or [])[:8],
            "plan_generado": plan.get("generado")}


# ------------------------------------------------------------------ actividad reciente (para la animación del panel)
VENTANA_H = 24


def _ts(s) -> dt.datetime | None:
    """ISO 8601 (con o sin zona) → datetime con zona UTC; None si no se entiende."""
    try:
        d = dt.datetime.fromisoformat(str(s).replace("Z", "+00:00"))
    except ValueError:
        return None
    return d if d.tzinfo else d.replace(tzinfo=dt.timezone.utc)


def _corto(t, n: int = 48) -> str:
    t = " ".join(str(t or "").split())
    return t if len(t) <= n else t[: n - 1].rstrip() + "…"


def calcular_incineradas(informe: dict | None, rechazadas: list[dict], ahora_dt: dt.datetime, max_lista: int = 40) -> dict:
    """Piezas desechadas (a la incineradora) en las últimas 24 h: las del robot aprobador (aprobador_informe.json,
    «incineradas») + las ROJAS del robot de calidad (estado «rechazada»). Cada una cuenta una sola vez (por slug).
    `rechazadas` = [{slug, titulo, motivo, fecha}] con fecha ISO completa (o solo día, que cuenta si es de hoy o ayer)."""
    corte = ahora_dt - dt.timedelta(hours=VENTANA_H)
    dias_ok = {ahora_dt.date().isoformat(), corte.date().isoformat()}
    vistas, filas = set(), []

    def dentro(f) -> dt.datetime | None:
        f = str(f or "")
        if len(f) <= 10:
            return dt.datetime.fromisoformat(f).replace(tzinfo=dt.timezone.utc) if fecha_valida(f) and f in dias_ok else None
        t = _ts(f)
        return t if t and corte <= t <= ahora_dt else None

    for h in (informe or {}).get("incineradas") or []:
        t = dentro(h.get("fecha"))
        clave = h.get("slug") or h.get("titulo")
        if t is None or clave in vistas:
            continue
        vistas.add(clave)
        mot = h.get("motivos") or h.get("motivo") or []
        mot = "; ".join(str(m) for m in mot) if isinstance(mot, list) else str(mot)
        filas.append((t, {"slug": h.get("slug") or "", "titulo": _corto(h.get("titulo") or h.get("slug")),
                          "motivo": _corto(mot or "sin motivo anotado", 140), "origen": "robot aprobador"}))
    for r in rechazadas:
        t = dentro(r.get("fecha"))
        clave = r.get("slug") or r.get("titulo")
        if t is None or clave in vistas:
            continue
        vistas.add(clave)
        filas.append((t, {"slug": r.get("slug") or "", "titulo": _corto(r.get("titulo") or r.get("slug")),
                          "motivo": _corto(r.get("motivo") or "rechazada por el control de calidad (ROJO)", 140),
                          "origen": "robot de calidad"}))
    filas.sort(key=lambda x: x[0], reverse=True)
    return {"incineradas_24h": len(filas), "incineradas": [f[1] for f in filas[:max_lista]]}


def _rechazadas_calidad(esp, reg: list[dict]) -> list[dict]:
    """Piezas en estado «rechazada» (registro.json y fabrica/trabajo/*/piezas.json) con la fecha más precisa disponible."""
    out = []
    for r in reg:
        if r.get("estado") == "rechazada":
            hist = [h.get("fecha") for h in (r.get("historial") or []) if h.get("fecha")]
            out.append({"slug": r.get("slug"), "titulo": r.get("titulo"), "motivo": r.get("motivo"),
                        "fecha": r.get("fecha_qc") or (hist[-1] if hist else r.get("fecha"))})
    for f in sorted((FABRICA / "trabajo").glob("*/piezas.json")) if (FABRICA / "trabajo").exists() else []:
        for r in leer_json(f, []) or []:
            if isinstance(r, dict) and r.get("estado") == "rechazada":
                out.append({"slug": r.get("slug"), "titulo": r.get("titulo"), "motivo": r.get("motivo"),
                            "fecha": r.get("fecha_qc") or f.parent.name[:10]})
    return out


def calcular_actividad(reg: list[dict], pubs: list[dict], aprobaciones: list[dict], manifiesto: dict,
                       en_curso: dict, esperan_ok: int, ahora_dt: dt.datetime, hoy_iso: str,
                       incineradas: dict | None = None) -> dict:
    """Actividad REAL de las últimas 24 h, solo con cuentas sobre lo que ya está en disco (nada inventado).
    `en_curso` = {"calculadoras_nuevas": n, "encargos_sin_texto": n}."""
    corte = ahora_dt - dt.timedelta(hours=VENTANA_H)
    ayer = corte.date().isoformat()
    eventos = []  # (instante, qué) de todo lo que cuenta como «hubo actividad»

    prod24, prod_hoy, por_cat, ultimas, por_idioma = 0, 0, {}, [], {}
    hoy_d = {"ok_robot": 0, "en_cola": 0, "desechadas": 0, "en_cinta": 0}
    for r in reg:
        t = _ts(r.get("fecha_qc")) if r.get("fecha_qc") else None
        e = r.get("estado")
        if (r.get("fecha") or "") == hoy_iso and e in ("en_proceso", "esperando_redaccion"):
            hoy_d["en_cinta"] += 1
        if t and t.astimezone(dt.timezone.utc).date().isoformat() == hoy_iso:
            prod_hoy += 1  # terminadas hoy (han pasado el control de calidad)
            if e in ("aprobada", "empaquetada", "publicada"):
                hoy_d["ok_robot"] += 1
            if e == "aprobada":
                hoy_d["en_cola"] += 1
            elif e in ("devuelta", "rechazada", "incinerada"):
                hoy_d["desechadas"] += 1
        if t:
            eventos.append((t, "pieza"))
            if t >= corte:
                prod24 += 1
                por_cat[r.get("categoria") or "otros"] = por_cat.get(r.get("categoria") or "otros", 0) + 1
                por_idioma[r.get("idioma") or "es"] = por_idioma.get(r.get("idioma") or "es", 0) + 1
                ultimas.append((t, {"categoria": r.get("categoria"), "titulo": r.get("titulo") or r.get("slug") or "",
                                    "idioma": r.get("idioma") or "es"}))
    ultimas.sort(key=lambda x: x[0], reverse=True)

    apr24 = 0
    for a in aprobaciones:
        t = _ts(a.get("fecha"))
        if t and a.get("decision") == "aprobar":
            eventos.append((t, "aprobacion"))
            apr24 += t >= corte

    pub_hoy = sum(1 for p in pubs if (p.get("fecha_publicacion") or "")[:10] == hoy_iso)
    # publicadas.csv solo trae el día: «en 24 h» = hoy y, si el reloj lo permite, ayer a partir de la misma hora
    pub24 = sum(1 for p in pubs if (p.get("fecha_publicacion") or "")[:10] in (hoy_iso, ayer))
    for p in pubs:
        f = (p.get("fecha_publicacion") or "")[:10]
        if fecha_valida(f):
            eventos.append((dt.datetime.fromisoformat(f).replace(tzinfo=dt.timezone.utc), "publicacion"))

    desc24, desc_ult = 0, None
    for v in (manifiesto or {}).values():
        t = _ts(v.get("fecha_descarga")) if isinstance(v, dict) else None
        if t:
            eventos.append((t, "descarga"))
            if t >= corte:
                desc24 += 1

    ultima = max((e for e in eventos if e[0] <= ahora_dt), key=lambda e: e[0], default=None)
    return {
        "ventana_h": VENTANA_H, "calculado": ahora_dt.strftime("%Y-%m-%dT%H:%M:%SZ"), "hoy": hoy_iso,
        "producidas_hoy": prod_hoy, "hoy_desglose": hoy_d, "producidas_24h": prod24, "producidas_24h_por_categoria": por_cat, "producidas_24h_por_idioma": por_idioma,
        "ultimas_producidas": [u[1] for u in ultimas[:3]],
        "esperan_ok": esperan_ok, "aprobadas_24h": apr24,
        "publicadas_hoy": pub_hoy, "publicadas_24h": pub24,
        "descargas_24h": desc24,
        "en_curso": {"calculadoras_nuevas": en_curso.get("calculadoras_nuevas", 0),
                     "encargos_sin_texto": en_curso.get("encargos_sin_texto", 0)},
        "ultima_actividad": ultima[0].strftime("%Y-%m-%dT%H:%M:%SZ") if ultima else None,
        "ultima_actividad_tipo": ultima[1] if ultima else None,
        **(incineradas or {"incineradas_24h": 0, "incineradas": []}),
    }


PAIS_DE_LOC = {"es": "ES", "fr": "FR", "en-us": "US", "de": "DE", "it": "IT", "en-gb": "GB"}
MAX_PLACAS = 40
CAT_OFICIAL = ("pensiones", "impuestos")  # única excepción: requieren verificación oficial


def _veredictos_robot(informe: dict | None, aprobaciones: list[dict], ahora_dt: dt.datetime) -> list[dict]:
    """Veredictos REALES del robot aprobador en las últimas 24 h, del más reciente al más antiguo: [{slug, titulo, fecha, estado, motivo}]
    con estado ok|incinerada. Fuente: «revisadas» (+ «incineradas») de aprobador_informe.json; si «revisadas» está vacío,
    se reconstruye con las decisiones de aprobaciones.json cuyo comentario empieza por «Robot aprobador»."""
    corte = ahora_dt - dt.timedelta(hours=VENTANA_H)
    vistos, filas = set(), []

    def poner(slug, titulo, fecha, estado, motivo):
        t = _ts(fecha)
        clave = slug or titulo
        if t is None or not (corte <= t <= ahora_dt) or not clave or clave in vistos:
            return
        vistos.add(clave)
        if isinstance(motivo, list):
            motivo = "; ".join(str(m) for m in motivo)
        filas.append((t, {"slug": slug or "", "titulo": titulo or slug or "", "fecha": t.strftime("%Y-%m-%dT%H:%M:%SZ"),
                          "estado": estado, "motivo": _corto(motivo or "", 140)}))

    inf = informe or {}
    revisadas = [h for h in (inf.get("revisadas") or []) if isinstance(h, dict)]
    for h in revisadas:
        v = "ok" if h.get("veredicto") == "ok" else "incinerada"
        poner(h.get("slug"), h.get("titulo"), h.get("fecha"), v, h.get("motivo"))
    for h in (inf.get("incineradas") or []):
        if isinstance(h, dict):
            poner(h.get("slug"), h.get("titulo"), h.get("fecha"), "incinerada", h.get("motivos") or h.get("motivo"))
    if not revisadas:
        for a in aprobaciones:
            com = str(a.get("comentario") or "")
            if not com.startswith("Robot aprobador"):
                continue
            ok = a.get("decision") == "aprobar"
            poner(a.get("slug"), a.get("titulo"), a.get("fecha"), "ok" if ok else "incinerada",
                  com.split(":", 1)[1].strip() if ":" in com else com)
    filas.sort(key=lambda x: x[0], reverse=True)
    return [f[1] for f in filas]


def calcular_placas(informe: dict | None, aprobaciones: list[dict], lote: list[dict], idiomas: dict,
                    ahora_dt: dt.datetime, max_n: int = MAX_PLACAS) -> dict:
    """Placas (tablillas) REALES para la escena: una por web. Estados: en_cinta | inspeccion | ok | incinerada.
    Prioriza lo más reciente: lo que el robot está inspeccionando, lo que va por la cinta y los últimos veredictos (24 h).
    También devuelve el marcador del robot (OK e incineradas en 24 h, o «en espera» si aún no ha dictaminado nada)."""
    veredictos = _veredictos_robot(informe, aprobaciones, ahora_dt)
    if _SOLO is not None:  # solo calculadoras: 1 tablilla = 1 calculadora (nada de vivienda en la cinta)
        veredictos = [v for v in veredictos if v.get("slug") in _SOLO[0]]
        lote = [r for r in lote if isinstance(r, dict) and (r.get("slug") in _SOLO[0] or r.get("categoria") in CAT_SOLO)]
    por_slug = {r.get("slug"): r for r in lote if isinstance(r, dict)}

    def placa(slug, titulo, estado, motivo, cat=None):
        r = por_slug.get(slug) or {}
        idi = str(r.get("idioma") or idiomas.get(slug) or loc_de_ruta(slug or "") or "es").lower()
        cat = cat or r.get("categoria")
        d = {"slug": slug or "", "titulo": _corto(titulo or slug, 60), "idioma": idi,
             "pais": str(r.get("pais") or PAIS_DE_LOC.get(idi) or idi.upper()), "estado": estado, "motivo": _corto(motivo or "", 140)}
        if cat in CAT_OFICIAL:
            d["verificacion_oficial"] = True
        return d

    en_veredicto = {v["slug"] for v in veredictos if v["slug"]}
    insp, cinta = [], []
    for r in lote:
        if not isinstance(r, dict) or r.get("slug") in en_veredicto:
            continue
        e = r.get("estado")
        if e in ("pendiente_revision", "aprobada"):
            insp.append(placa(r.get("slug"), r.get("titulo"), "inspeccion", "el robot la está revisando"))
        elif e in ("en_proceso", "esperando_redaccion"):
            cinta.append(placa(r.get("slug"), r.get("titulo"), "en_cinta", "en producción"))
    insp, cinta = insp[::-1], cinta[::-1]  # las más recientes primero
    rev = [placa(v["slug"], v["titulo"], v["estado"], v["motivo"] or ("OK del robot" if v["estado"] == "ok" else "sin motivo anotado"))
           for v in veredictos]
    n_insp, n_cinta = min(len(insp), 4), min(len(cinta), 10)
    n_rev = min(len(rev), max_n - n_insp - n_cinta)
    n_cinta = min(len(cinta), max_n - n_insp - n_rev)
    placas = insp[:n_insp] + cinta[:n_cinta] + rev[:n_rev]
    ok = sum(1 for v in veredictos if v["estado"] == "ok")
    return {"placas": placas[:max_n],
            "robot": {"ok_24h": ok, "incineradas_24h": len(veredictos) - ok, "en_espera": not veredictos}}


def vehiculo_reparto(n: int) -> dict:
    """Vehículo de reparto según cuántas páginas salen de golpe: ≤10 moto · 11–100 furgoneta · 101–500 camión rígido mediano ·
    >500 tráiler articulado (uno por cada ~1000 páginas, máximo 4, repartiendo la carga)."""
    n = max(0, int(n or 0))
    if n <= 10:
        tipo, k = "moto", 1
    elif n <= 100:
        tipo, k = "furgoneta", 1
    elif n <= 500:
        tipo, k = "camion", 1
    else:
        tipo, k = "trailer", min(4, max(1, -(-n // 1000)))
    return {"tipo": tipo, "vehiculos": k, "por_vehiculo": -(-n // k) if n else 0}


MAX_PAGINAS_REPARTO = 2000


def ultima_publicacion(pubs: list[dict], hora_iso: str | None = None, titulos: dict | None = None) -> dict | None:
    """Tanda publicada más reciente: la fecha más nueva de publicadas.csv, cuántas páginas salieron ese día (`n`), cuántas por
    idioma/país (para colorear las cajas) y el vehículo que las reparte. `hora_iso` = última modificación de publicadas.csv."""
    fechas = [(p.get("fecha_publicacion") or "")[:10] for p in pubs]
    fechas = [f for f in fechas if fecha_valida(f)]
    if not fechas:
        return None
    ult = max(fechas)
    por_idioma: dict[str, int] = {}
    paginas: list[dict] = []
    titulos = titulos or {}
    for p in pubs:
        if (p.get("fecha_publicacion") or "")[:10] == ult:
            idi = loc_de_ruta(p.get("url") or "") or "es"
            por_idioma[idi] = por_idioma.get(idi, 0) + 1
            if len(paginas) < MAX_PAGINAS_REPARTO:  # 1 caja = 1 web; el resto (si hay más del tope) va sin título
                slug = p.get("slug") or ""
                paginas.append({"slug": slug, "titulo": _corto(titulos.get(slug) or slug, 60), "idioma": idi})
    n = sum(por_idioma.values())
    return {"fecha": ult, "hora": hora_iso, "n": n, "por_idioma": por_idioma, "paginas": paginas, "vehiculo": vehiculo_reparto(n)}


def actividad(esp, reg: list[dict], pubs: list[dict], esperan_ok: int) -> dict:
    manifiesto = leer_json(RAIZ / "data" / "raw" / "manifest.json", {}) or {}
    aprob = (leer_json(esp.aprobaciones_p, {}) or {}).get("decisiones") or []
    nuevas = sorted([*(FABRICA / "nuevas").glob("*.json"), *(FABRICA / "nuevas" / "pendientes").glob("*.json")])
    sin_texto = 0
    if esp.encargos.exists():
        sin_texto = sum(1 for e in esp.encargos.glob("*.md") if not (esp.redaccion / e.name).exists())
    ahora_dt = dt.datetime.now(dt.timezone.utc)
    inc = calcular_incineradas(leer_json(FABRICA / "aprobador_informe.json", {}) or {}, _rechazadas_calidad(esp, reg), ahora_dt)
    act = calcular_actividad(reg, pubs, aprob, manifiesto, {"calculadoras_nuevas": len(nuevas), "encargos_sin_texto": sin_texto},
                             esperan_ok, ahora_dt, hoy(), inc)
    lote = []
    try:
        act_lote = (FABRICA / "trabajo" / "ACTUAL").read_text(encoding="utf-8").strip()
        lote = leer_json(FABRICA / "trabajo" / act_lote / "piezas.json", []) or []
    except OSError:
        pass
    idiomas = {r.get("slug"): r.get("idioma") for r in reg if r.get("idioma")}
    for f in pubs:
        idiomas.setdefault(f.get("slug"), loc_de_ruta(f.get("url") or ""))
    pl = calcular_placas(leer_json(FABRICA / "aprobador_informe.json", {}) or {}, aprob, lote, idiomas, ahora_dt)
    act.update(pl)
    try:
        hora = dt.datetime.fromtimestamp(esp.publicadas_p.stat().st_mtime, dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    except OSError:
        hora = None
    act["ultima_publicacion"] = ultima_publicacion(pubs, hora, {r.get("slug"): r.get("titulo") for r in reg if r.get("slug") and r.get("titulo")})
    return act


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
                  "categoria": (info.get(f["slug"]) or {}).get("categoria"),
                  "idioma": loc_de_ruta(f["url"]) or (info.get(f["slug"]) or {}).get("idioma") or "es"} for f in pubs[-50:]]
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
    """Envoltorio: el filtro «solo calculadoras» cambia esp.registro SOLO mientras se calcula el panel; se restaura siempre,
    porque anotar_registro() lee esp.registro() para reescribir registro.json (si quedara filtrado, borraría las demás fichas)."""
    orig = esp.registro
    try:
        return _completar(esp, est)
    finally:
        esp.registro = orig


def _completar(esp, est: dict) -> dict:
    """Rellena en `est` todo lo que el panel lee (se llama justo antes de escribir estado.json / estado.js)."""
    global _PUBLICADAS, _SOLO
    reg = esp.registro()
    piezas = esp.piezas_visibles()
    solo = esp.config.get("solo_categorias")
    if solo:  # decisión del titular (19/12/2026): el panel muestra solo calculadoras (y sus visitas)
        cats = {t.get("slug"): t.get("categoria") for t in catalogo_cache().values()}
        _SOLO = ({s_ for s_, c in cats.items() if c in solo},
                 ("/calculadoras/", "/en-us/calculators/", "/en-gb/calculators/", "/de/rechner/", "/fr/calculateurs/", "/it/calcolatori/"))
        reg = [r for r in reg if r.get("categoria") in solo]
        piezas = [p for p in piezas if p.get("categoria") in solo]
        _orig = esp.registro
        esp.registro = lambda *a, **k: [r for r in _orig(*a, **k) if r.get("categoria") in solo]  # se restaura en completar()
    else:
        _SOLO = None
    _PUBLICADAS = {f["slug"] for f in cargar_publicadas(esp)[0]}
    est["piezas"] = [pieza_panel(esp, p) for p in piezas]
    # Solo las ÁMBAR esperan tu OK (las verdes salen solas; las rojas no admiten decisión)
    est["ingresos_config"] = esp.config.get("ingresos")  # supuestos del titular para estimar ingresos
    _o = leer_json(RAIZ / "data" / "ordenes.json", {"ordenes": []})
    est["ordenes"] = (_o.get("ordenes") or [])[-30:]  # órdenes que diste al robot y qué se hizo con ellas
    est["esperando_ok"] = [p["id"] for p in piezas if p.get("estado") == "aprobada"
                           and (p.get("semaforo") == "ambar" or esp.config.get("aprobacion") == "manual")]
    est["paleta_pais"] = {"paises": PALETA_PAIS, "reserva": COLORES_RESERVA, "desconocido": COLOR_DESCONOCIDO}
    est["publicacion"] = publicacion(esp)
    est["actividad"] = actividad(esp, reg, cargar_publicadas(esp)[0], len(est["esperando_ok"]))
    est["ia"] = esp.ia_conteo()
    est["cola"], est["siguiente_tanda"] = cola_y_tanda(esp, reg)
    est["dashboard"], derivados = dashboard(esp, reg)
    if solo and isinstance(est["dashboard"].get("por_categoria"), dict):
        est["dashboard"]["por_categoria"] = {k: v for k, v in est["dashboard"]["por_categoria"].items() if k in solo}
    # avisos = persistentes (topes, errores de aprobaciones...) + los que se recalculan en cada pasada (CSV manuales)
    est["avisos"] = list(est.get("avisos_fijos", [])) + derivados
    return est
