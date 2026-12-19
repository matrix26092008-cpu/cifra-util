#!/usr/bin/env python3
"""Estación 2 · Selector.

Ordena los temas del radar por demanda y elige los siguientes, respetando:
  - máximo `max_paginas_dia` páginas nuevas al día (contando lo ya seleccionado hoy en otros lotes);
  - máximo `max_fraccion_categoria` de las páginas nuevas del día en una misma categoría
    (con 5 al día y 40 % -> como mucho 2 por categoría y día);
  - no repite temas ya aprobados/empaquetados ni en espera de redacción;
  - no gasta cupo en temas bloqueados (pensiones/impuestos sin fórmula verificada o sin datos).
  - PRIORIDAD a los temas que devolviste (rechazar / pedir cambios, fabrica/cola_devuelta.json): van delante
    del radar, con tus comentarios, pero respetando los mismos topes de día y de categoría.
Salida: trabajo/<lote>/piezas.json (piezas en_proceso) y seleccion.json (razones de cada descarte).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "lib"))
from catalogo import catalogo  # noqa: E402
from fabrica_comun import arrancar, escribir_json, hoy, leer_json  # noqa: E402
from seleccion import ESTADOS_QUE_CUENTAN, bloqueo, seleccionar  # noqa: E402,F401  (se reexportan: los usan los tests)


def main():
    esp, a = arrancar("e2")
    d = esp.dir_lote(a.lote)
    radar = leer_json(d / "radar.json")
    if radar is None:
        esp.log("e2", "error", "Falta radar.json en el lote")
        esp.estacion("e2", "error")
        return 1
    temas = catalogo()
    cola = {c["tema"]: c for c in leer_json(esp.cola_p, [])}
    devueltos = [{"tema": t, "categoria": c["categoria"], "puntuacion": float("inf"), "devuelto": True}
                 for t, c in cola.items() if t in temas]
    candidatos = devueltos + [t for t in radar["temas"] if t["tema"] not in cola]
    solo = esp.config.get("solo_categorias")
    if solo:  # decisión del titular (19/12/2026): solo calculadoras
        candidatos = [c for c in candidatos if c["tema"] in temas and temas[c["tema"]].get("categoria") in solo]
    elegidos, descartes = seleccionar(candidatos, esp.registro(), esp.config["max_paginas_dia"],
                                      esp.config["max_fraccion_categoria"], hoy(), temas)
    piezas = []
    for n, c in enumerate(elegidos, 1):
        t = temas[c["tema"]]
        p = {"id": f"{d.name}-{n:02d}", "tema": t["id"], "categoria": t["categoria"], "slug": t["slug"],
             "titulo": t.get("titulo_provisional") or t["nombre_zona"], "estacion": "e2", "estado": "en_proceso",
             "motivo": None, "lote": d.name, "fecha": hoy(),
             "idioma": t.get("idioma", "es"), "pais": t.get("pais", "ES"), "tipo": t.get("tipo"),
             "puntuacion_demanda": None if c.get("devuelto") else c["puntuacion"]}
        if c.get("devuelto"):
            # Vuelve con tus comentarios (se acumulan) y con la huella de los textos que rechazaste
            d_ = cola[c["tema"]]
            p["comentarios_usuario"] = d_.get("comentarios_usuario", [])
            p["textos_devueltos"] = d_.get("textos_devueltos", [])
            p["titulo"] = d_.get("titulo") or p["titulo"]
        piezas.append(p)
        esp.anotar_registro(p)
    if any(p["tema"] in cola for p in piezas):
        for p in piezas:
            cola.pop(p["tema"], None)  # ya está en curso: sus comentarios viajan con la pieza (y en registro.json)
        escribir_json(esp.cola_p, list(cola.values()))
    escribir_json(d / "seleccion.json", {"elegidos": [p["tema"] for p in piezas], "descartados": descartes})
    esp.guardar_piezas(piezas, d.name)
    for x in descartes:
        esp.log("e2", "info", f"No se elige {x['tema']}: {x['motivo']}")
    esp.log("e2", "info", f"Seleccionadas {len(piezas)} piezas: " + ", ".join(p["slug"] for p in piezas))
    esp.estacion("e2", "ok", len(piezas))
    return 0


if __name__ == "__main__":
    sys.exit(main())
