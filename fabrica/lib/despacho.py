"""Despacho: qué páginas de listas_para_publicar/ salen hoy a la web. Lo usan scripts/construir.py (qué entra en
sitio/), scripts/publicar.py (qué se anota como publicado) y el panel (indicador de rampa y motos).

Reglas (fabrica/config.json → «robot» y «publicacion»):
  1. PUERTA DEL ROBOT. Una página solo puede estar en la web si su ficha tiene veredicto del robot, ese veredicto
     coincide con la última revisión del robot en fabrica/registro.json, la huella sha256 de la página es la que
     se revisó, y además:
       - verde → vale (salvo categorías de «siempre_ambar», que necesitan siempre tu OK);
       - ámbar → solo con tu aprobación registrada («por»: «titular»);
       - rojo o sin veredicto → nunca.
  2. RAMPA (opcional). Con «escalones», tope de hoy = min(escalón actual, max_paginas_dia); sin escalones no hay
     tope. Las que no caben esperan (orden de producción).
  3. PAUSA. Con data/PAUSA_PUBLICACION no sale ninguna página nueva (las ya publicadas siguen). Con
     «publicacion_automatica»: false solo salen las que aprobaste tú («por»: «titular»).
"""
from __future__ import annotations

import csv
import datetime as dt
import hashlib
import json
from pathlib import Path

LIB = Path(__file__).resolve().parent
FABRICA = LIB.parent
RAIZ = FABRICA.parent


def _json(p: Path, defecto=None):
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return defecto


def config() -> dict:
    return _json(FABRICA / "config.json", {})


def pausa_p(raiz: Path = RAIZ) -> Path:
    return raiz / "data" / "PAUSA_PUBLICACION"


def pausada(raiz: Path = RAIZ) -> bool:
    return pausa_p(raiz).exists()


def publicadas(raiz: Path = RAIZ) -> dict[str, str]:
    """{slug: fecha_publicacion} de data/publicadas.csv."""
    ruta = raiz / "data" / "publicadas.csv"
    if not ruta.exists():
        return {}
    with ruta.open(encoding="utf-8", newline="") as f:
        return {r["slug"]: r.get("fecha_publicacion", "") for r in csv.DictReader(f) if r.get("slug")}


def puerta_robot(ficha: dict, html_p: Path, registro: dict, cfg: dict) -> str | None:
    """None si la página puede salir; si no, el motivo."""
    sem = ficha.get("semaforo") or (ficha.get("calidad") or {}).get("semaforo")
    if sem not in ("verde", "ambar"):
        return "sin veredicto verde o ámbar del robot" if sem != "rojo" else "el robot la marcó en rojo"
    r = registro.get(ficha.get("pieza"))
    revs = [e for e in ((r or {}).get("historial") or []) if e.get("evento") == "revision_robot"]
    if not revs:
        return "el registro no tiene ninguna revisión del robot para esta pieza"
    if revs[-1].get("semaforo") != sem:
        return f"la ficha dice {sem} y la última revisión del robot dice {revs[-1].get('semaforo')}"
    if not html_p.exists() or hashlib.sha256(html_p.read_bytes()).hexdigest() != ficha.get("sha256"):
        return "la página no es la que revisó el robot (huella sha256 distinta)"
    por = (ficha.get("aprobacion") or {}).get("por")
    siempre = set(cfg.get("robot", {}).get("siempre_ambar", ["pensiones", "impuestos"]))
    if sem == "ambar" or ficha.get("categoria") in siempre:
        decisiones = [e for e in r.get("historial") if e.get("evento") == "decision"]
        if por != "titular" or not decisiones or decisiones[-1].get("por") != "titular" or decisiones[-1].get("decision") != "aprobar":
            return "necesita tu OK y no consta en el registro"
    return None


def escalon(cfg: dict, pubs: dict[str, str], hoy: str) -> tuple[int, int]:
    """(índice del escalón 0.., tope de hoy)."""
    p = cfg.get("publicacion", {})
    esc = p.get("escalones") or []
    if not esc:  # sin escalones: sin tope diario de publicación
        return 0, int(cfg.get("max_paginas_dia", 10 ** 9))
    desde = p.get("rampa_desde") or hoy
    dias = sorted({f for f in pubs.values() if desde <= f < hoy})
    i = min(len(esc) - 1, len(dias) // max(1, int(p.get("dias_por_escalon", 1))))
    return i, min(esc[i], int(cfg.get("max_paginas_dia", esc[i])))


def plan(raiz: Path = RAIZ, hoy: str | None = None, cfg: dict | None = None, registro_p: Path | None = None) -> dict:
    """Qué páginas entran hoy en el sitio y por qué las demás no.

    Devuelve {"incluir": [fichas], "nuevas_hoy": [slugs], "en_espera_tope": [slugs], "bloqueadas": {slug: motivo},
              "pausada", "escalones", "escalon_actual" (1..), "tope_hoy", "publicadas_hoy"}.
    Cada ficha incluida lleva _origen (Path del index.html) y _href (ruta relativa en el sitio)."""
    hoy = hoy or dt.date.today().isoformat()
    cfg = cfg if cfg is not None else config()
    listas = raiz / "listas_para_publicar"
    reg_l = _json(registro_p or FABRICA / "registro.json", []) or []
    registro = {r.get("id"): r for r in reg_l}
    orden = {r.get("id"): n for n, r in enumerate(reg_l)}
    pubs = publicadas(raiz)
    i, tope = escalon(cfg, pubs, hoy)
    desde = cfg.get("publicacion", {}).get("rampa_desde") or hoy
    hoy_ya = sorted(s for s, f in pubs.items() if f == hoy and f >= desde)
    pausa = pausada(raiz)
    incluir, candidatas, bloqueadas = [], [], {}
    for fp in sorted(listas.glob("*/ficha.json")) if listas.exists() else []:
        ficha = _json(fp, {})
        ruta = ficha.get("ruta_publicacion", "")
        partes = Path(ruta).parts
        if len(partes) < 3 or partes[0] != "sitio" or ".." in partes or not (fp.parent / "index.html").exists():
            raise SystemExit(f"Ficha no válida en {fp.relative_to(raiz)} (ruta «{ruta}»)")
        ficha["_origen"] = fp.parent / "index.html"
        ficha["_href"] = "/".join(partes[1:])
        motivo = puerta_robot(ficha, ficha["_origen"], registro, cfg)
        if motivo:
            bloqueadas[ficha.get("slug") or fp.parent.name] = motivo
            continue
        if ficha["slug"] in pubs:
            incluir.append(ficha)  # ya estaba publicada: sigue
        else:
            candidatas.append(ficha)
    candidatas.sort(key=lambda f: (orden.get(f.get("pieza"), 10 ** 9), f["slug"]))
    auto = bool(cfg.get("publicacion", {}).get("publicacion_automatica", False))
    if not auto:  # frenos o prueba de calidad: solo sale lo que aprobaste tú expresamente
        candidatas = [f for f in candidatas if (f.get("aprobacion") or {}).get("por") == "titular"]
    cupo = 0 if pausa else max(0, tope - len(hoy_ya))
    nuevas = candidatas[:cupo]
    return {"incluir": incluir + nuevas, "nuevas_hoy": [f["slug"] for f in nuevas],
            "en_espera_tope": [f["slug"] for f in candidatas[cupo:]], "bloqueadas": bloqueadas, "pausada": pausa,
            "escalones": cfg.get("publicacion", {}).get("escalones") or [], "escalon_actual": i + 1,
            "tope_hoy": tope, "publicadas_hoy": len(hoy_ya), "publicacion_automatica": auto}
