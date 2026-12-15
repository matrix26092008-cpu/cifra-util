#!/usr/bin/env python3
"""Prueba del control de calidad (robot de la estación 6) con páginas ESTROPEADAS A PROPÓSITO.

Parte de una página real ya aprobada (tests/muestras/pieza_zaragoza) y fabrica variantes con un error cada una.
Pasa el robot por todas y comprueba que cada una recibe el semáforo esperado y por el motivo correcto.
Escribe el resultado en fabrica/informes/prueba_qa.md.

  .venv/bin/python scripts/prueba_qa.py            solo prueba
  .venv/bin/python scripts/prueba_qa.py --aplicar  y además pone publicacion_automatica en true si TODO
                                                   sale como se espera, o en false si algo falla
Código de salida: 0 si todo sale como se espera, 1 si no.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
MUESTRA = RAIZ / "tests" / "muestras" / "pieza_zaragoza"
datos0 = json.loads((MUESTRA / "datos.json").read_text(encoding="utf-8"))
# La muestra se juzga con la fecha en que se fabricó: así la prueba no caduca por la antigüedad de sus datos
os.environ.setdefault("FABRICA_HOY", datos0["ficha"]["fuente_vt"]["fecha_descarga"][:10])
os.environ["FABRICA_SIN_E2E"] = "1"  # los tests del proyecto se pasan aparte
sys.path[:0] = [str(RAIZ / "fabrica" / "lib"), str(RAIZ / "fabrica" / "estaciones")]
from catalogo import catalogo  # noqa: E402
from fabrica_comun import Espacio  # noqa: E402
import e6_calidad as e6  # noqa: E402


def _urls_fuentes():
    f = datos0["ficha"]
    return {fu[c] for k, fu in f.items() if k.startswith("fuente_") and isinstance(fu, dict)
            for c in ("url", "url_pagina") if fu.get(c)}


def quitar_fuentes(d: Path):
    h = (d / "index.html").read_text(encoding="utf-8")
    for u in sorted(_urls_fuentes(), key=len, reverse=True):
        h = h.replace(u.replace("&", "&amp;"), "#").replace(u, "#")
    (d / "index.html").write_text(h, encoding="utf-8")


def cambiar_cifra(d: Path):
    t = (d / "texto.txt").read_text(encoding="utf-8")
    (d / "texto.txt").write_text(t.replace("2240,3", "2260,3", 1), encoding="utf-8")


def quitar_fechas(d: Path):
    h = (d / "index.html").read_text(encoding="utf-8")
    (d / "index.html").write_text(re.sub(r"\b\d{2}/\d{2}/20\d{2}\b", "", h), encoding="utf-8")


def titulo_largo(d: Path):
    m = json.loads((d / "redaccion_meta.json").read_text(encoding="utf-8"))
    m["titulo"] = "Zaragoza, por debajo de la media española pero lejos de su pico de 2007"  # 71 caracteres
    (d / "redaccion_meta.json").write_text(json.dumps(m, ensure_ascii=False), encoding="utf-8")


def quitar_aviso(d: Path):
    h = (d / "index.html").read_text(encoding="utf-8")
    aviso = json.loads((RAIZ / "fabrica" / "config.json").read_text(encoding="utf-8"))["calidad"]["aviso_obligatorio"]
    (d / "index.html").write_text(h.replace(aviso, ""), encoding="utf-8")


def _id_zaragoza() -> str:
    """Id de la pieza real de Zaragoza más reciente (cambia al reconstruir las páginas)."""
    reg = json.loads((RAIZ / "fabrica" / "registro.json").read_text(encoding="utf-8"))
    ids = [r["id"] for r in reg if r.get("tema") == "viv-M50297" and r.get("estado") in ("aprobada", "empaquetada")]
    return ids[-1] if ids else "sin-pieza-zaragoza"


ZARAGOZA = {"id": _id_zaragoza(), "tema": "viv-M50297", "slug": "precio-vivienda-municipio-zaragoza", "categoria": "vivienda"}
CASOS = [
    # (nombre, pieza, tema del catálogo, cambio, semáforo esperado, comprobación que debe saltar)
    ("Página correcta (control)", ZARAGOZA, "viv-M50297", None, "verde", None),
    ("Sin fuente: se quitan los enlaces a las fuentes oficiales", ZARAGOZA, "viv-M50297", quitar_fuentes, "rojo", "fuente_oficial"),
    ("Cifra distinta a la oficial: 2240,3 → 2260,3 €/m²", ZARAGOZA, "viv-M50297", cambiar_cifra, "rojo", "cifras"),
    ("Duplicada: el mismo tema ya está publicado", dict(ZARAGOZA, id="prueba-duplicada"), "viv-M50297", None, "rojo", "sin_duplicados"),
    ("Casi idéntica con otro nombre (clon de Zaragoza)", dict(ZARAGOZA, id="prueba-clon", tema="prueba-clon", slug="prueba-clon"),
     "viv-M50297", None, "rojo", "texto_unico"),
    ("Sin nota de método («Tu caso concreto puede variar.»)", ZARAGOZA, "viv-M50297", quitar_aviso, "rojo", "aviso"),
    ("Titular (H1) de 71 caracteres (máx. 70)", ZARAGOZA, "viv-M50297", titulo_largo, "rojo", "seo"),
    ("Sin fecha de actualización de la fuente (no concluyente)", ZARAGOZA, "viv-M50297", quitar_fechas, "ambar", "fecha_vigencia"),
    ("Pensiones con fórmula sin verificar en BOE/Seguridad Social", dict(ZARAGOZA, categoria="pensiones"),
     "pen-pensiones-minimas", None, "ambar", "formula"),
]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--aplicar", action="store_true")
    a = ap.parse_args()
    esp = Espacio()
    temas = catalogo()
    cfg, rcfg = esp.config["calidad"], esp.config["robot"]
    filas, ok_total = [], True
    with tempfile.TemporaryDirectory() as tmp:
        for n, (nombre, pieza, tema, cambio, esperado, salta) in enumerate(CASOS, 1):
            d = Path(tmp) / f"caso{n}"
            shutil.copytree(MUESTRA, d)
            if cambio:
                cambio(d)
            t = dict(temas[tema], categoria=pieza["categoria"])
            inf = e6.revisar_pieza(esp, dict(pieza), d, t, cfg, rcfg, [])
            marcadas = {c["id"]: c for c in inf["lista"] if c["resultado"] != "ok"}
            bien = inf["semaforo"] == esperado and (salta is None or salta in marcadas)
            ok_total &= bien
            filas.append((nombre, esperado, inf["semaforo"], bien, inf["motivo"] or "—"))
    lin = ["# Prueba del control de calidad", "",
           f"Fecha de la prueba: {os.environ['FABRICA_HOY']} (la de la muestra). Base: página real de Zaragoza.", "",
           "| # | Caso | Esperado | Resultado | ¿Bien? | Motivo que da el robot |", "|---|---|---|---|---|---|"]
    for i, (nombre, esp_, res, bien, motivo) in enumerate(filas, 1):
        lin.append(f"| {i} | {nombre} | {esp_.upper()} | {res.upper()} | {'sí' if bien else '**NO**'} | {motivo.replace('|', '/')} |")
    lin += ["", f"**Resultado: {'TODO CORRECTO' if ok_total else 'HAY FALLOS'}** "
                f"({sum(f[3] for f in filas)}/{len(filas)} casos como se esperaba)."]
    if a.aplicar:
        cp = RAIZ / "fabrica" / "config.json"
        c = json.loads(cp.read_text(encoding="utf-8"))
        c["publicacion"]["publicacion_automatica"] = bool(ok_total)
        cp.write_text(json.dumps(c, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        lin.append(f"\npublicacion_automatica → **{str(bool(ok_total)).lower()}**")
    salida = RAIZ / "fabrica" / "informes" / "prueba_qa.md"
    salida.parent.mkdir(parents=True, exist_ok=True)
    salida.write_text("\n".join(lin) + "\n", encoding="utf-8")
    print("\n".join(lin))
    return 0 if ok_total else 1


if __name__ == "__main__":
    sys.exit(main())
