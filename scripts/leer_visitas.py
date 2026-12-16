#!/usr/bin/env python3
"""Descarga el contador propio de páginas vistas (worker/index.js) y reescribe data/visitas.csv.

  .venv/bin/python scripts/leer_visitas.py                       # contra la web publicada
  .venv/bin/python scripts/leer_visitas.py --url http://localhost:8787/_estadisticas.json   # contra wrangler dev

Las filas del contador (origen «contador») se SUSTITUYEN por lo que devuelve el servidor (guarda 400 días);
las filas de cualquier otro origen (p. ej. Search Console) se conservan tal cual. Si la descarga falla o la
respuesta no es válida, no se toca el fichero y el script sale con código 1 y un mensaje claro.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import io
import json
import os
import re
import sys
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
URL_DEFECTO = "https://cifra-util.matrix26092008.workers.dev/_estadisticas.json"
CSV_DEFECTO = RAIZ / "data" / "visitas.csv"
CABECERA = ["fecha", "url_o_slug", "visitas", "origen"]
ORIGEN = "contador"
RE_RUTA = re.compile(r"^/[A-Za-z0-9\-._~%/]{0,199}$")


class ErrorVisitas(Exception):
    pass


def descargar(url: str, intentos: int = 3, espera: float = 2.0, timeout: float = 20.0, abrir=None, dormir=time.sleep) -> dict:
    """GET con timeout y reintentos limitados (espera creciente). Devuelve el JSON; lanza ErrorVisitas si no se puede."""
    abrir = abrir or urllib.request.urlopen
    ultimo = "sin intentos"
    for i in range(1, intentos + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "cifra-util-leer-visitas"})
            with abrir(req, timeout=timeout) as r:
                cuerpo = r.read(20_000_000)
            datos = json.loads(cuerpo.decode("utf-8"))
            if not isinstance(datos, dict):
                raise ValueError("la respuesta no es un objeto JSON")
            return datos
        except (urllib.error.URLError, OSError, ValueError, TimeoutError) as e:
            ultimo = f"{type(e).__name__}: {e}"
            if i < intentos:
                dormir(espera * i)
    raise ErrorVisitas(f"no se pudo descargar {url} tras {intentos} intentos ({ultimo})")


def fecha_valida(s: str) -> bool:
    try:
        return bool(re.fullmatch(r"\d{4}-\d{2}-\d{2}", s)) and bool(dt.date.fromisoformat(s))
    except ValueError:
        return False


def filas_contador(datos: dict) -> list[list[str]]:
    """{dias:{fecha:{ruta:n}}} → filas [fecha, ruta, n, 'contador'] ordenadas. Ignora lo mal formado."""
    dias = datos.get("dias")
    if not isinstance(dias, dict):
        raise ErrorVisitas("la respuesta no tiene el campo «dias» esperado")
    filas = []
    for fecha, rutas in dias.items():
        if not fecha_valida(str(fecha)) or not isinstance(rutas, dict):
            continue
        for ruta, n in rutas.items():
            if isinstance(n, bool) or not isinstance(n, int) or n < 0 or not isinstance(ruta, str) or not RE_RUTA.match(ruta):
                continue
            filas.append([fecha, ruta, str(n), ORIGEN])
    filas.sort(key=lambda f: (f[0], f[1]))
    return filas


def leer_otros(ruta: Path) -> list[list[str]]:
    """Filas del CSV actual que NO son del contador (se conservan sin tocar)."""
    if not ruta.exists():
        return []
    texto = ruta.read_text(encoding="utf-8-sig")
    otros = []
    filas = list(csv.reader(io.StringIO(texto)))
    for n, f in enumerate(filas):
        if n == 0 and [c.strip().lower() for c in f[:4]] == CABECERA:
            continue
        if not any(c.strip() for c in f):
            continue
        if len(f) >= 4 and f[3].strip().lower() == ORIGEN:
            continue
        otros.append(f)
    return otros


def escribir(ruta: Path, otros: list[list[str]], nuevas: list[list[str]]) -> None:
    ruta.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=ruta.parent, prefix=".visitas_", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as fh:
            w = csv.writer(fh, lineterminator="\n")
            w.writerow(CABECERA)
            w.writerows(otros)
            w.writerows(nuevas)
        os.replace(tmp, ruta)
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise


def filas_paises(datos: dict) -> list[list[str]]:
    """{paises:{fecha:{pais:{ruta:n}}}} → filas [fecha, pais, ruta, n]. País = código de 2 letras de Cloudflare
    («XX» = desconocido). Las respuestas antiguas sin «paises» dan una lista vacía."""
    filas = []
    for fecha, paises in (datos.get("paises") or {}).items():
        if not fecha_valida(str(fecha)) or not isinstance(paises, dict):
            continue
        for pais, rutas in paises.items():
            if not (isinstance(pais, str) and re.fullmatch(r"[A-Z][A-Z0-9]", pais)) or not isinstance(rutas, dict):
                continue
            for ruta, n in rutas.items():
                if isinstance(n, bool) or not isinstance(n, int) or n < 0 or not isinstance(ruta, str) or not RE_RUTA.match(ruta):
                    continue
                filas.append([fecha, pais, ruta, str(n)])
    filas.sort()
    return filas


def escribir_paises(ruta: Path, filas: list[list[str]]) -> None:
    ruta.parent.mkdir(parents=True, exist_ok=True)
    tmp = ruta.with_suffix(".tmp")
    with open(tmp, "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["fecha", "pais", "ruta", "visitas"])
        w.writerows(filas)
    os.replace(tmp, ruta)


def actualizar(url: str, ruta_csv: Path, **kw) -> tuple[int, int]:
    """(filas del contador escritas, filas de otros orígenes conservadas). Escribe también visitas_paises.csv
    al lado del CSV principal."""
    datos = descargar(url, **kw)
    nuevas = filas_contador(datos)
    otros = leer_otros(ruta_csv)
    escribir(ruta_csv, otros, nuevas)
    escribir_paises(ruta_csv.with_name(ruta_csv.stem + "_paises.csv"), filas_paises(datos))
    return len(nuevas), len(otros)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--url", default=URL_DEFECTO, help="dirección de _estadisticas.json (por defecto la web publicada)")
    ap.add_argument("--csv", type=Path, default=CSV_DEFECTO, help="fichero a reescribir (por defecto data/visitas.csv)")
    ap.add_argument("--intentos", type=int, default=3)
    ap.add_argument("--timeout", type=float, default=20.0)
    a = ap.parse_args(argv)
    try:
        n, o = actualizar(a.url, a.csv, intentos=max(1, a.intentos), timeout=a.timeout)
    except ErrorVisitas as e:
        print(f"leer_visitas: ERROR: {e}. No se ha modificado {a.csv}.", file=sys.stderr)
        return 1
    print(f"leer_visitas: {n} filas del contador escritas en {a.csv} ({o} filas de otros orígenes conservadas).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
