#!/usr/bin/env python3
"""Valida que NINGUNA cifra de data/*.json carezca de metadatos.

Regla por cada número (int/float, no booleanos):
  1. El objeto que lo contiene tiene 'periodo' o 'vigencia' (texto no vacío y con formato válido).
  2. Algún objeto antecesor tiene un bloque 'fuente' con organismo, url (https), url_pagina,
     licencia y fecha_descarga, y su url pertenece a un dominio oficial permitido.
Además: los periodos son AAAA, AAAA-MM, AAAA-MM-DD o AAAAT[1-4] y no hay periodos duplicados por serie.

Sale con código 1 si hay cualquier fallo (para que la fábrica lo use como control bloqueante).
Uso: .venv/bin/python scripts/validar_datos.py [ficheros...]
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

RAIZ = Path(__file__).resolve().parent.parent
DATA = RAIZ / "data"
RX_PERIODO = re.compile(r"^(\d{4}T[1-4]|\d{4}-(0[1-9]|1[0-2])-\d{2}|\d{4}-(0[1-9]|1[0-2])|\d{4})$")
CAMPOS_FUENTE = ("organismo", "url", "url_pagina", "licencia", "fecha_descarga")
# Organismos públicos / bancos centrales de los datos internacionales (data/intl_*.json); lista única en comun_intl.py
sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun_intl import DOMINIOS_INTL  # noqa: E402

# Ficheros de data/ que no contienen cifras estadísticas (configuración / diagnóstico)
EXCLUIDOS = {"alias_municipios.json",
             "aprobaciones.json", "ordenes.json"}  # ficheros de control del titular (OK y órdenes), no contienen cifras


def dominios_oficiales() -> set[str]:
    reg = json.loads((RAIZ / "fuentes" / "fuentes.json").read_text(encoding="utf-8"))
    return (set(reg["dominios_permitidos"]) | {"www.boe.es", "sede.agenciatributaria.gob.es", "www.seg-social.es"}
            | DOMINIOS_INTL)


def fuente_valida(f, dominios) -> str | None:
    if not isinstance(f, dict):
        return "bloque 'fuente' no es un objeto"
    for c in CAMPOS_FUENTE:
        if not f.get(c):
            return f"fuente sin '{c}'"
    for c in ("url", "url_pagina", "licencia"):
        u = urlparse(f[c])
        if u.scheme != "https" or u.hostname not in dominios:
            return f"fuente.{c} no es https de un dominio oficial: {f[c]}"
    return None


def validar(obj, ruta, fuente_ok, errores, dominios, contador):
    if isinstance(obj, dict):
        if "fuente" in obj:
            e = fuente_valida(obj["fuente"], dominios)
            if e:
                errores.append(f"{ruta}: {e}")
            else:
                fuente_ok = True
        tiene_periodo = isinstance(obj.get("periodo") or obj.get("vigencia"), str)
        if tiene_periodo:
            p = obj.get("periodo") or obj.get("vigencia")
            if not RX_PERIODO.match(p):
                errores.append(f"{ruta}: periodo/vigencia con formato inválido {p!r}")
        for k, v in obj.items():
            if k == "fuente":
                continue
            sub = f"{ruta}.{k}"
            if isinstance(v, (int, float)) and not isinstance(v, bool):
                contador[0] += 1
                if not tiene_periodo:
                    errores.append(f"{sub}: cifra {v} sin 'periodo' ni 'vigencia'")
                if not fuente_ok:
                    errores.append(f"{sub}: cifra {v} sin bloque 'fuente' válido")
            else:
                validar(v, sub, fuente_ok, errores, dominios, contador)
        # periodos duplicados dentro de una serie
        obs = obj.get("observaciones")
        if isinstance(obs, list):
            vistos = [o.get("periodo") for o in obs if isinstance(o, dict)]
            if len(vistos) != len(set(vistos)):
                errores.append(f"{ruta}: periodos duplicados en observaciones")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            sub = f"{ruta}[{i}]"
            if isinstance(v, (int, float)) and not isinstance(v, bool):
                contador[0] += 1
                errores.append(f"{sub}: cifra {v} suelta en una lista (sin periodo)")
            else:
                validar(v, sub, fuente_ok, errores, dominios, contador)


def main(argv) -> int:
    ficheros = [Path(a) for a in argv] or sorted(p for p in DATA.glob("*.json") if p.name not in EXCLUIDOS)
    dominios = dominios_oficiales()
    total_err = 0
    for p in ficheros:
        datos = json.loads(p.read_text(encoding="utf-8"))
        errores, contador = [], [0]
        validar(datos, p.name, False, errores, dominios, contador)
        if contador[0] == 0:
            errores.append(f"{p.name}: no contiene ninguna cifra (¿fichero vacío?)")
        estado = "OK " if not errores else "FALLO"
        print(f"[{estado}] {p.name}: {contador[0]} cifras comprobadas, {len(errores)} errores")
        for e in errores[:20]:
            print("   -", e)
        if len(errores) > 20:
            print(f"   ... y {len(errores) - 20} más")
        total_err += len(errores)
    return 1 if total_err else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
