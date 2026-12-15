#!/usr/bin/env python3
"""Vuelve a pasar el ROBOT INSPECTOR por las páginas ya empaquetadas (listas_para_publicar/).

Sirve para páginas aprobadas antes de que existiera el semáforo, o cuando cambian los criterios del robot.
Para cada página empaquetada: repite TODAS las comprobaciones de la estación 6 sobre su carpeta de trabajo,
guarda el veredicto en calidad.json, en la ficha del paquete y en el historial de fabrica/registro.json.
  verde  → queda aprobada por el robot y puede seguir en la web.
  ámbar  → la puerta de publicación la bloquea hasta que des tu OK en el panel.
  rojo   → bloqueada y devuelta a la cola con el motivo, para que la fábrica la rehaga.
No publica nada.  Uso: .venv/bin/python fabrica/reverificar.py [--espacio RUTA]
"""
import argparse
import hashlib
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI / "lib"))
sys.path.insert(0, str(AQUI / "estaciones"))
from catalogo import catalogo  # noqa: E402
from fabrica_comun import Espacio, ahora, escribir_json, leer_json  # noqa: E402
import e6_calidad as e6  # noqa: E402


def devolver_roja(esp, piezas, p, motivo) -> None:
    """Una página empaquetada que ahora sale ROJA vuelve a la cola para rehacerla (la puerta ya la bloquea)."""
    ruta_txt = esp.redaccion / f"{p['slug']}.md"
    huella = hashlib.sha256(ruta_txt.read_bytes()).hexdigest() if ruta_txt.exists() else None
    cola = [c for c in leer_json(esp.cola_p, []) if c["tema"] != p["tema"]]
    com = {"fecha": ahora(), "decision": "cambios", "comentario": f"Robot (reverificación): {motivo}"}
    p["comentarios_usuario"] = (p.get("comentarios_usuario") or []) + [com]
    cola.append({"tema": p["tema"], "categoria": p["categoria"], "slug": p["slug"], "titulo": p["titulo"],
                 "comentarios_usuario": p["comentarios_usuario"], "textos_devueltos": [huella] if huella else [],
                 "devuelta_el": com["fecha"]})
    escribir_json(esp.cola_p, cola)
    p["estado"], p["estacion"] = "devuelta", "e6"
    piezas.remove(p)
    esp.anotar_registro(p, {"fecha": com["fecha"], "evento": "devuelta", "por": "robot", "motivo": motivo})


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--espacio")
    a = ap.parse_args()
    esp = Espacio(Path(a.espacio) if a.espacio else None)
    temas = catalogo()
    cfg, rcfg = esp.config["calidad"], esp.config["robot"]
    fallos_tests = e6.ejecutar_tests()
    print("Tests del proyecto:", "OK" if not fallos_tests else "; ".join(fallos_tests))
    cuenta = {"verde": 0, "ambar": 0, "rojo": 0}
    problemas = []
    for lote in esp.lotes():
        piezas = esp.piezas(lote)
        cambio = False
        for p in list(piezas):
            if p.get("estado") != "empaquetada":
                continue
            d = esp.trabajo / lote / p["id"]
            ficha_p = esp.listas / p["slug"] / "ficha.json"
            ficha = leer_json(ficha_p, None)
            if not ficha:
                problemas.append(f"{p['slug']}: no hay ficha en {ficha_p}")
                continue
            inf = e6.revisar_pieza(esp, p, d, temas[p["tema"]], cfg, rcfg, fallos_tests)
            # la página publicada debe ser exactamente la revisada
            pub = esp.listas / p["slug"] / "index.html"
            if not pub.exists() or hashlib.sha256(pub.read_bytes()).digest() != hashlib.sha256((d / "index.html").read_bytes()).digest():
                inf["comprobaciones"].setdefault("construccion", []).append("la página empaquetada no es la de la carpeta de trabajo")
                inf["semaforo"], inf["lista"], inf["motivo"] = e6.veredicto(inf["comprobaciones"], p["categoria"], rcfg)
            escribir_json(d / "calidad.json", inf)
            sem = inf["semaforo"]
            cuenta[sem] += 1
            p["semaforo"] = sem
            p["motivo"] = inf["motivo"]
            cambio = True
            ficha["semaforo"] = sem
            ficha["calidad"] = inf
            evento_dec = None
            if sem == "verde" and p.get("categoria") not in rcfg["siempre_ambar"]:
                ap_ = dict(ficha.get("aprobacion") or {})
                if ap_.get("por") != "titular":
                    ficha["aprobacion"] = {"fecha": ahora(), "por": "robot",
                                           "comentario": "Aprobada por el robot al reverificar: todas las comprobaciones en verde"}
                    evento_dec = {"fecha": ahora(), "evento": "decision", "por": "robot", "decision": "aprobar",
                                  "semaforo": sem, "comentario": ficha["aprobacion"]["comentario"]}
            else:
                problemas.append(f"{p['slug']}: {sem.upper()} → {inf['motivo']}")
            escribir_json(ficha_p, ficha)
            esp.anotar_registro(p, e6.evento_robot(inf))
            if evento_dec:
                esp.anotar_registro(p, evento_dec)
            if sem == "rojo":
                devolver_roja(esp, piezas, p, inf["motivo"])
        if cambio:
            esp.guardar_piezas(piezas, lote)
    print(f"Robot: {cuenta['verde']} verdes, {cuenta['ambar']} ámbar, {cuenta['rojo']} rojas")
    for x in problemas:
        print("  ·", x)
    return 0


if __name__ == "__main__":
    sys.exit(main())
