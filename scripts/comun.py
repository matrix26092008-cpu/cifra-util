"""Utilidades compartidas por los scripts del proyecto (sin red, sin estado global)."""
from __future__ import annotations

import json
import re
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DATA = RAIZ / "data"
RAW = DATA / "raw"
FUENTES = RAIZ / "fuentes" / "fuentes.json"


def cargar_json(ruta: Path):
    with open(ruta, encoding="utf-8") as f:
        return json.load(f)


def guardar_json(ruta: Path, obj, compacto: bool = False) -> None:
    ruta.parent.mkdir(parents=True, exist_ok=True)
    with open(ruta, "w", encoding="utf-8") as f:
        if compacto:
            json.dump(obj, f, ensure_ascii=False, separators=(",", ":"))
        else:
            json.dump(obj, f, ensure_ascii=False, indent=1)
        f.write("\n")


def registro_fuentes() -> dict:
    return cargar_json(FUENTES)


def fuente(fid: str) -> dict:
    reg = registro_fuentes()
    for f in reg["fuentes"]:
        if f["id"] == fid:
            return f
    raise KeyError(f"Fuente desconocida: {fid}")


def manifest() -> dict:
    ruta = RAW / "manifest.json"
    return cargar_json(ruta) if ruta.exists() else {}


def meta_fuente(fid: str) -> dict:
    """Bloque 'fuente' que acompaña a cada dataset: identifica el origen de cada cifra."""
    f = fuente(fid)
    lic = registro_fuentes()["licencias"][f["licencia"]]
    m = manifest().get(f["fichero"], {})
    return {
        "id": f["id"],
        "organismo": f["organismo"],
        "operacion": f["operacion"],
        "tabla": f["tabla"],
        "unidad": f["unidad"],
        "url": f["url"],
        "url_pagina": f["url_pagina"],
        "url_metodologia": f.get("url_metodologia"),
        "licencia": lic["url"],
        "cita": lic["cita"],
        "fecha_descarga": m.get("fecha_descarga"),
        "ultima_actualizacion_fuente": m.get("last_modified"),
        "sha256": m.get("sha256"),
    }


def sin_acentos(s: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


ARTICULOS = ("el", "la", "los", "las", "l'", "a", "o", "os", "as", "es", "sa", "s'", "els", "les")


def normaliza_nombre(s: str) -> str:
    """Clave de comparación para nombres de territorios.

    'Ejido (El)' -> 'el ejido'; 'Ejido, El' -> 'el ejido'; quita acentos, signos y espacios dobles.
    """
    s = sin_acentos(str(s)).lower().strip()
    s = s.replace("’", "'")
    m = re.match(r"^(.*?)\s*\(([^)]*)\)\s*$", s)
    if m and m.group(2).strip() in ARTICULOS:
        s = f"{m.group(2).strip()} {m.group(1)}"
    m = re.match(r"^(.*?),\s*([^,]+)$", s)
    if m and m.group(2).strip() in ARTICULOS:
        s = f"{m.group(2).strip()} {m.group(1)}"
    s = s.replace("l' ", "l'").replace("'", "")
    s = re.sub(r"[^a-z0-9/ ]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def variantes_nombre(s: str) -> set[str]:
    """Un municipio bilingüe 'A/B' o 'B/A' puede aparecer con cualquiera de sus formas."""
    out = {normaliza_nombre(s)}
    if "/" in s:
        for parte in s.split("/"):
            out.add(normaliza_nombre(parte))
    return {x for x in out if x}


def periodo(anyo: int, trimestre: int) -> str:
    if not (1 <= trimestre <= 4) or not (1990 <= anyo <= 2100):
        raise ValueError(f"Periodo imposible: {anyo} T{trimestre}")
    return f"{anyo}T{trimestre}"


CODIGOS_NO_DATO = {"n.r", "n.r.", "n.s", "n.s.", "n,s,", ".", ",", "-", ""}  # "n,s," y "," son erratas de la fuente
