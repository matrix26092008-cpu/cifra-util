#!/usr/bin/env python3
"""Estación 7 · Empaquetado.

Copia cada pieza aprobada a paquetes/<fecha>/<slug>/ lista para subir, con su ficha (fuentes,
control de calidad, huella sha256). NO publica nada: la publicación la haces tú.
Ruta prevista al publicar: sitio/vivienda/<slug>/index.html (los enlaces relativos cuentan con ello).
"""
import hashlib
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "lib"))
from fabrica_comun import arrancar, escribir_json, hoy, leer_json  # noqa: E402


def main():
    esp, a = arrancar("e7")
    d = esp.dir_lote(a.lote)
    piezas = esp.piezas(d.name)
    destino_dia = esp.paquetes / hoy()
    n = 0
    for p in piezas:
        if p["estado"] != "aprobada":
            continue
        dst = destino_dia / p["slug"]
        dst.mkdir(parents=True, exist_ok=True)
        shutil.copy2(d / p["id"] / "index.html", dst / "index.html")
        html = (dst / "index.html").read_bytes()
        datos = leer_json(d / p["id"] / "datos.json")
        f = datos["ficha"]
        escribir_json(dst / "ficha.json", {
            "pieza": p["id"], "tema": p["tema"], "categoria": p["categoria"], "slug": p["slug"], "titulo": p["titulo"],
            "ruta_publicacion": f"sitio/{p['categoria']}/{p['slug']}/index.html",
            "periodo_datos": f["periodo"],
            "fuentes": sorted({f[k]["url"] for k in f if k.startswith("fuente_") and isinstance(f[k], dict)}),
            "redaccion": leer_json(d / p["id"] / "redaccion_meta.json"),
            "calidad": leer_json(d / p["id"] / "calidad.json"),
            "sha256": hashlib.sha256(html).hexdigest(),
            "publicado": False,
        })
        p["estado"] = "empaquetada"
        p["estacion"] = "e7"
        esp.anotar_registro(p)
        n += 1
        esp.log("e7", "ok", f"{p['slug']} empaquetada en {dst.relative_to(esp.base)} (sin publicar)")
    if n:
        lineas = [f"# Paquetes del {hoy()} — SIN PUBLICAR", "",
                  "Para publicar una página, copia su carpeta a `sitio/<categoría>/<slug>/` y sube `sitio/`.", ""]
        for x in sorted(destino_dia.iterdir()):
            if x.is_dir():
                fi = leer_json(x / "ficha.json")
                lineas.append(f"- `{x.name}/` — {fi['titulo']} (datos {fi['periodo_datos']})")
        (destino_dia / "LEEME.md").write_text("\n".join(lineas) + "\n", encoding="utf-8")
    esp.guardar_piezas(piezas, d.name)
    esp.estacion("e7", "ok", n)
    return 0


if __name__ == "__main__":
    sys.exit(main())
