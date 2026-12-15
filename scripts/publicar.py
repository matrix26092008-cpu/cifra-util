#!/usr/bin/env python3
"""Publica la web con un solo comando: fábrica → sitio → comprobaciones → git commit → git push.

La web se sirve desde Cloudflare Workers (wrangler.jsonc), que publica sola la carpeta sitio/ cada vez que
llega un commit nuevo a la rama main. Este script NO sube nada si falla cualquier comprobación.
Solo salen páginas que pasaron el robot (verde, o ámbar con tu OK), con el tope diario de la rampa
(fabrica/lib/despacho.py). Con la publicación en pausa (fabrica/pausa.py publicacion on) no se sube nada.

Uso:
  .venv/bin/python scripts/publicar.py                 # fábrica + construir + comprobar + commit + push
  .venv/bin/python scripts/publicar.py --sin-fabrica   # solo reconstruir y publicar lo que ya hay
  .venv/bin/python scripts/publicar.py --sin-subir     # todo menos el push (para revisar antes)
  .venv/bin/python scripts/publicar.py --completo      # además, los tests de punta a punta de la fábrica

Comprobaciones bloqueantes antes de subir:
  - url_base (https) y titular (nombre y email; NIF y domicilio si hay anuncios) en web/plantilla/config.json
  - validar_datos.py: ninguna cifra sin fuente ni fecha
  - tests de Python y de JavaScript
  - el sitio no carga nada de otros servidores, no tiene huecos sin rellenar ni datos legales pendientes
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PY = sys.executable
SITIO = RAIZ / "sitio"
CONFIG = RAIZ / "web" / "plantilla" / "config.json"
# Qué se versiona en cada publicación (el resto del proyecto se commitea a mano)
RUTAS_PUBLICACION = ["sitio", "listas_para_publicar", "fabrica/redaccion", "fabrica/registro.json",
                     "data/aprobaciones.json", "data/publicadas.csv", "data/visitas.csv"]


def paso(titulo: str):
    print(f"\n== {titulo}", flush=True)


def ejecutar(cmd: list[str], env=None) -> None:
    r = subprocess.run(cmd, cwd=RAIZ, env=env)
    if r.returncode != 0:
        raise SystemExit(f"FALLO: {' '.join(cmd)} (código {r.returncode}). No se publica nada.")


def comprobar_config() -> list[str]:
    cfg = json.loads(CONFIG.read_text(encoding="utf-8"))
    errores = []
    base = cfg.get("url_base", "").strip()
    if not re.fullmatch(r"https://[a-z0-9.-]+(/[A-Za-z0-9._~-]+)*", base):
        errores.append("url_base vacía o no es https (p.ej. https://cifra-util.pages.dev) en web/plantilla/config.json")
    t = cfg.get("titular", {})
    obligatorios = ["nombre", "email"] + (["nif", "domicilio"] if cfg.get("anuncios_activos") else [])
    for campo in obligatorios:
        if not str(t.get(campo, "")).strip():
            errores.append(f"falta titular.{campo} en web/plantilla/config.json (aviso legal, art. 10 LSSI)")
    if t.get("email") and not re.fullmatch(r"[^@\s]+@[^@\s]+\.[a-z]{2,}", t["email"].strip()):
        errores.append("titular.email no parece un correo válido")
    return errores


# Recursos que el navegador descargaría solo (los enlaces <a> y los <link rel="canonical"/"alternate"> no cargan nada)
EXTERNO = re.compile(r"""<(?:script|img|iframe|source|video|audio|embed|object)\b[^>]*\b(?:src|data)=["']?https?://"""
                     r"""|<link\b(?![^>]*\brel=["']?(?:canonical|alternate)\b)[^>]*\bhref=["']?https?://""", re.I)


def comprobar_sitio() -> list[str]:
    errores = []
    paginas = sorted(SITIO.rglob("*.html"))
    if not paginas:
        return ["sitio/ está vacío"]
    for p in paginas:
        t = p.read_text(encoding="utf-8")
        rel = p.relative_to(RAIZ)
        if EXTERNO.search(t):
            errores.append(f"{rel}: carga un recurso de otro servidor")
        if "{{" in t:
            errores.append(f"{rel}: hueco de plantilla sin rellenar")
        if "[pendiente de completar]" in t:
            errores.append(f"{rel}: datos legales pendientes")
        if p.name != "404.html" and 'rel="canonical"' not in t:
            errores.append(f"{rel}: sin enlace canónico")
    for f in ("robots.txt", "sitemap.xml", "_headers", "aviso-legal.html", "privacidad.html", "404.html"):
        if not (SITIO / f).exists():
            errores.append(f"falta sitio/{f}")
    return errores


def anotar_publicadas() -> int:
    """Anota en data/publicadas.csv las páginas nuevas de hoy según el despacho (puerta del robot + tope del día)
    y añade el evento «publicada» a su historial en fabrica/registro.json."""
    import csv
    sys.path.insert(0, str(RAIZ / "fabrica" / "lib"))
    import despacho
    cfg = json.loads(CONFIG.read_text(encoding="utf-8"))
    base = cfg["url_base"].strip().rstrip("/")
    ruta = RAIZ / "data" / "publicadas.csv"
    if not ruta.exists():
        ruta.write_text("slug,url,fecha_publicacion\n", encoding="utf-8")
    pl = despacho.plan(RAIZ)
    hoy = dt.date.today().isoformat()
    por_slug = {f["slug"]: f for f in pl["incluir"]}
    nuevas = []
    for slug in pl["nuevas_hoy"]:
        rel = Path(por_slug[slug]["ruta_publicacion"]).relative_to("sitio").as_posix()
        url = f"{base}/{rel[:-len('index.html')]}" if rel.endswith("index.html") else f"{base}/{rel}"
        nuevas.append([slug, url, hoy])
    if nuevas:
        with ruta.open("a", encoding="utf-8", newline="") as f:
            csv.writer(f).writerows(nuevas)
        reg_p = RAIZ / "fabrica" / "registro.json"
        reg = json.loads(reg_p.read_text(encoding="utf-8"))
        piezas = {por_slug[s]["pieza"]: u for s, u, _ in nuevas}
        ahora = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        for r in reg:
            if r.get("id") in piezas:
                r.setdefault("historial", []).append({"fecha": ahora, "evento": "publicada", "url": piezas[r["id"]]})
        reg_p.write_text(json.dumps(reg, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    if pl["en_espera_tope"]:
        print(f"  · {len(pl['en_espera_tope'])} páginas aprobadas esperan al tope de mañana")
    if pl["bloqueadas"]:
        print(f"  · {len(pl['bloqueadas'])} páginas bloqueadas por la puerta del robot (ver construir)")
    return len(nuevas)


def publicacion_pausada() -> bool:
    return (RAIZ / "data" / "PAUSA_PUBLICACION").exists()


def git(*args, check=True) -> subprocess.CompletedProcess:
    r = subprocess.run(["git", *args], cwd=RAIZ, capture_output=True, text=True)
    if check and r.returncode != 0:
        raise SystemExit(f"FALLO: git {' '.join(args)}\n{r.stdout}{r.stderr}")
    return r


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--sin-fabrica", action="store_true", help="no ejecutar la fábrica")
    ap.add_argument("--sin-subir", action="store_true", help="no hacer git push")
    ap.add_argument("--completo", action="store_true", help="incluir los tests de punta a punta de la fábrica")
    ap.add_argument("--demanda", help="CSV de demanda para la fábrica (por defecto data/demanda.csv)")
    a = ap.parse_args()

    paso("1/6 Configuración de publicación")
    errores = comprobar_config()
    if errores:
        print("\n".join(f"  ✗ {e}" for e in errores))
        raise SystemExit("No se publica nada hasta completar la configuración.")
    print("  ✓ url_base y titular completos")

    if not a.sin_fabrica:
        paso("2/6 Fábrica (radar → … → empaquetado)")
        cmd = [PY, "fabrica/ejecutar.py"] + (["--demanda", a.demanda] if a.demanda else [])
        r = subprocess.run(cmd, cwd=RAIZ)
        if r.returncode == 3:
            print("  · La fábrica está en pausa o esperando redacción: se publica lo que ya estaba aprobado.")
        elif r.returncode != 0:
            raise SystemExit(f"FALLO: la fábrica terminó con código {r.returncode}. No se publica nada.")
    else:
        paso("2/6 Fábrica: omitida (--sin-fabrica)")

    paso("3/6 Construir el sitio")
    ejecutar([PY, "scripts/construir.py"])

    paso("4/6 Comprobaciones de datos y tests")
    ejecutar([PY, "scripts/validar_datos.py"])
    env = dict(os.environ)
    if not a.completo:
        env["FABRICA_SIN_E2E"] = "1"
    ejecutar([PY, "-m", "unittest", "discover", "-s", "tests", "-q"], env=env)
    tests_js = sorted(str(p.relative_to(RAIZ)) for p in (RAIZ / "tests").glob("*.test.js"))
    if tests_js:
        ejecutar(["node", "--test", *tests_js])

    paso("5/6 Comprobaciones del sitio")
    errores = comprobar_sitio()
    if errores:
        print("\n".join(f"  ✗ {e}" for e in errores))
        raise SystemExit("No se publica nada.")
    n = len(list(SITIO.rglob("*.html")))
    print(f"  ✓ {n} páginas sin recursos externos, con canónico y datos legales")

    paso("6/6 Guardar y subir")
    anotadas = anotar_publicadas()
    if anotadas:
        print(f"  ✓ {anotadas} páginas nuevas anotadas en data/publicadas.csv")
    existentes = [r for r in RUTAS_PUBLICACION if (RAIZ / r).exists()]
    git("add", "-A", "--", *existentes)
    cambios = git("diff", "--cached", "--name-status", "--", "sitio").stdout.split("\n")
    nuevas = [l.split("\t")[-1] for l in cambios if l.startswith("A\t") and l.endswith(".html")]
    if git("diff", "--cached", "--quiet", check=False).returncode == 0:
        print("  · Nada nuevo que publicar.")
    else:
        hoy = dt.date.today().isoformat()
        mensaje = f"Publicación {hoy}: {len(nuevas)} páginas nuevas"
        if nuevas:
            mensaje += "\n\n" + "\n".join(f"- {x}" for x in nuevas)
        git("commit", "-q", "-m", mensaje)
        print(f"  ✓ commit: {mensaje.splitlines()[0]}")
    if a.sin_subir:
        print("  · Sin subir (--sin-subir).")
        return 0
    if git("remote", "get-url", "origin", check=False).returncode != 0:
        print("  · No hay repositorio remoto «origin»: queda guardado en local, sin publicar.")
        return 0
    if publicacion_pausada():
        print("  · PUBLICACIÓN EN PAUSA (data/PAUSA_PUBLICACION): el commit queda en local y no se sube.")
        return 0
    rama = git("rev-parse", "--abbrev-ref", "HEAD").stdout.strip()
    for intento in range(4):
        r = git("push", "-u", "origin", rama, check=False)
        if r.returncode == 0:
            print(f"  ✓ subido a origin/{rama}: Cloudflare lo publicará en un minuto")
            return 0
        print(f"  · push falló (intento {intento + 1}/4): {r.stderr.strip()[:200]}")
        time.sleep(2 ** (intento + 1))
    raise SystemExit("FALLO: no se pudo subir. El commit queda en local; vuelve a lanzar el script.")


if __name__ == "__main__":
    sys.exit(main())
