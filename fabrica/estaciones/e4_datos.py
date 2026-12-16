#!/usr/bin/env python3
"""Estación 4 · Datos.

Carga y valida las fuentes oficiales y deja en cada pieza su recorte de datos con metadatos.
  1. (Opcional, --descargar) baja de nuevo los ficheros oficiales y los reprocesa.
  2. Ejecuta scripts/validar_datos.py: si falla, se rechazan TODAS las piezas del lote.
  3. Comprueba que existen los ficheros originales y que la descarga no es demasiado antigua.
  4. Escribe trabajo/<lote>/<pieza>/datos.json (ficha de la zona + lista de cifras citables).
"""
import datetime as dt
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "lib"))
import calculadoras as calc  # noqa: E402
import vivienda as V  # noqa: E402
import vivienda_intl as VI  # noqa: E402
from catalogo import catalogo  # noqa: E402
from fabrica_comun import RAIZ, activas, arrancar, escribir_json, leer_json, rechazar  # noqa: E402

PY = sys.executable


def main():
    esp, a = arrancar("e4")
    d = esp.dir_lote(a.lote)
    piezas = esp.piezas(d.name)
    if a.descargar:
        for s in ("descargar.py", "procesar_vivienda.py"):
            r = subprocess.run([PY, str(RAIZ / "scripts" / s)], capture_output=True, text=True)
            esp.log("e4", "info" if r.returncode == 0 else "error", f"{s}: código {r.returncode}")
            if r.returncode:
                esp.estacion("e4", "error")
                return 1
    r = subprocess.run([PY, str(RAIZ / "scripts" / "validar_datos.py")], capture_output=True, text=True)
    problemas = []
    if r.returncode != 0:
        problemas.append("validar_datos.py falla: hay cifras sin fuente/periodo")
    man = leer_json(RAIZ / "data" / "raw" / "manifest.json", {})
    max_dias = esp.config["datos"]["max_dias_desde_descarga"]
    hoy = dt.datetime.now(dt.timezone.utc)
    for fichero, m in man.items():
        edad = (hoy - dt.datetime.fromisoformat(m["fecha_descarga"].replace("Z", "+00:00"))).days
        if edad > max_dias:
            problemas.append(f"{fichero} descargado hace {edad} días (máx. {max_dias}): ejecuta con --descargar")
    if problemas:
        for p in activas(piezas):
            rechazar(p, "e4", "; ".join(problemas))
            esp.anotar_registro(p)
        esp.guardar_piezas(piezas, d.name)
        esp.log("e4", "error", "Datos no válidos: " + "; ".join(problemas))
        esp.estacion("e4", "error")
        return 1
    esp.log("e4", "info", "Fuentes validadas: " + r.stdout.strip().replace("\n", " | "))
    temas = catalogo()
    n = 0
    for p in activas(piezas):
        t = temas[p["tema"]]
        p["estacion"] = "e4"
        if VI.es_intl(t):
            ficha = VI.ficha(t)
            viejas = [fu["id"] for k, fu in ficha.items() if k.startswith("fuente_") and isinstance(fu, dict) and fu.get("fecha_descarga")
                      and (hoy - dt.datetime.fromisoformat(fu["fecha_descarga"]).replace(tzinfo=dt.timezone.utc)).days > max_dias]
            if viejas:
                rechazar(p, "e4", f"Datos de {', '.join(viejas)} descargados hace más de {max_dias} días: ejecuta con --descargar")
                esp.anotar_registro(p)
            else:
                escribir_json(d / p["id"] / "datos.json", {"ficha": ficha, "cifras_citables": sorted(set(VI.cifras_citables(ficha)))})
                n += 1
        elif t["categoria"] == "vivienda":
            ficha = V.ficha_zona(t["zona"])
            escribir_json(d / p["id"] / "datos.json", {"ficha": ficha, "cifras_citables": sorted(set(V.cifras_citables(ficha)))})
            n += 1
        elif t["categoria"] == "calculadoras":
            f = calc.formula(t["formula"])
            datos = {"calculadora": f, "cifras_citables": sorted(set(calc.cifras_citables(f))), "periodo_datos": None,
                     "ficha": None, "actualizado": f["verificado_el"]}
            dv = calc.datos_calculadora(f)
            if dv:
                datos.update({"periodo_datos": dv["periodo"], "datos_incrustados": dv["datos"], "fuentes_datos": dv["fuentes"],
                              "actualizado": max(fu["ultima_actualizacion_fuente"] for fu in dv["fuentes"])[:10]})
            escribir_json(d / p["id"] / "datos.json", datos)
            n += 1
        else:
            rechazar(p, "e4", "No hay cargador de datos oficiales para esta categoría todavía.")
            esp.anotar_registro(p)
    esp.guardar_piezas(piezas, d.name)
    esp.log("e4", "info", f"Recortes de datos preparados: {n}")
    esp.estacion("e4", "ok", n)
    return 0


if __name__ == "__main__":
    sys.exit(main())
