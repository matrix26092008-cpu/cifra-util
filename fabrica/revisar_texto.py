#!/usr/bin/env python3
"""Revisión rápida de textos de fabrica/redaccion/ ANTES de pasar por la fábrica (para redactar en lote).

Aplica las mismas comprobaciones de texto que el control de calidad (estación 6): cifras permitidas,
longitud, términos prohibidos y similitud con los demás textos. No sustituye al control de calidad:
la página final la vuelve a revisar la estación 6 (fuentes, fechas, aviso, HTML, tests).

Uso: .venv/bin/python fabrica/revisar_texto.py --encargos DIR fabrica/redaccion/precio-....md [...]
     (DIR: carpeta con los encargos generados por la estación 5; de ahí salen las cifras permitidas)
Sale con código 1 si algún texto falla.
"""
import argparse
import re
import sys
from pathlib import Path

FAB = Path(__file__).resolve().parent
sys.path.insert(0, str(FAB / "lib"))
sys.path.insert(0, str(FAB / "estaciones"))
from e5_construccion import leer_redaccion, texto_plano  # noqa: E402
from e6_calidad import c_cifras, c_longitud, c_terminos, shingles, similitud  # noqa: E402
from fabrica_comun import leer_json  # noqa: E402
from catalogo import catalogo  # noqa: E402

CFG = leer_json(FAB / "config.json")["calidad"]


def citables(encargo: Path) -> list[float]:
    t = encargo.read_text(encoding="utf-8")
    m = re.search(r"Lista completa de valores citables[^:]*:\s*(.+)", t)
    if not m:
        raise SystemExit(f"{encargo}: sin lista de valores citables")
    out = []
    for x in re.split(r",\s+", m.group(1).strip()):
        out.append(float(x))  # los encargos escriben los valores citables con punto decimal y sin miles, en todos los idiomas
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--encargos", required=True)
    ap.add_argument("textos", nargs="+")
    a = ap.parse_args()
    todos = {}
    for p in (FAB / "redaccion").glob("*.md"):
        try:
            todos[p.stem] = texto_plano(leer_redaccion(p)[1])
        except ValueError as e:  # un texto antiguo con la cabecera rota no debe impedir revisar los demás
            print(f"AVISO {p.name}: no se compara ({e})", file=sys.stderr)
    malos = 0
    for ruta in map(Path, a.textos):
        fallos = []
        try:
            meta, cuerpo = leer_redaccion(ruta)
        except ValueError as e:
            print(f"FALLA {ruta.name}: {e}")
            malos += 1
            continue
        enc = Path(a.encargos) / ruta.name
        if not enc.exists():
            print(f"FALLA {ruta.name}: no hay encargo {enc}")
            malos += 1
            continue
        texto = texto_plano(cuerpo)
        total = " ".join([meta.get("titulo", ""), meta.get("descripcion", ""), meta.get("entradilla", ""), texto])
        loc = (catalogo().get(meta.get("tema")) or {}).get("idioma", "es")  # idioma de la página: formato de los números
        fallos += c_cifras(total, citables(enc), CFG, loc)
        fallos += c_longitud(texto, CFG)
        fallos += c_terminos(total, CFG, loc)
        if len(meta.get("titulo", "")) > 70:
            fallos.append(f"título de {len(meta['titulo'])} caracteres (máx. 70)")
        if meta.get("titulo_seo"):  # calculadora: <title> de 50 a 60 y descripción de 140 a 160 caracteres
            if not 50 <= len(meta["titulo_seo"]) <= 60:
                fallos.append(f"titulo_seo de {len(meta['titulo_seo'])} caracteres (entre 50 y 60)")
            if not 140 <= len(meta.get("descripcion", "")) <= 160:
                fallos.append(f"descripción de {len(meta.get('descripcion', ''))} caracteres (entre 140 y 160)")
            if len(meta.get("h1", "")) > 70:
                fallos.append(f"h1 de {len(meta['h1'])} caracteres (máx. 70)")
        elif len(meta.get("descripcion", "")) > 155:
            fallos.append(f"descripción de {len(meta['descripcion'])} caracteres (máx. 155)")
        s = shingles(texto, CFG["tamano_shingle"])
        peor = max(((similitud(s, shingles(t, CFG["tamano_shingle"])), n) for n, t in todos.items() if n != ruta.stem),
                   default=(0.0, None))
        if peor[0] > CFG["max_similitud"]:
            fallos.append(f"similitud {peor[0]:.2f} con {peor[1]}")
        if fallos:
            malos += 1
            print(f"FALLA {ruta.name}: " + " | ".join(fallos))
        else:
            print(f"OK    {ruta.name} (similitud máx. {peor[0]:.2f}, {len(texto.split())} palabras)")
    return 1 if malos else 0


if __name__ == "__main__":
    sys.exit(main())
