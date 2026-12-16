#!/usr/bin/env python3
"""Estación 1 · Radar de demanda.

Lee data/demanda.csv (lo rellenas tú pegando datos de Search Console o Google Trends; aquí no se
automatiza Google) y agrupa las consultas por tema del catálogo. Abre un lote nuevo.

Formatos admitidos:
  - Propio:  fecha,consulta,impresiones,clics,visitas,interes_trends,origen
  - Export de Search Console (Consultas): "Consultas principales,Clics,Impresiones,CTR,Posición"
Las filas con números inválidos se descartan y se anotan (no detienen la estación).

Si no hay ninguna fila y config «sin_demanda» = «poblacion», ordena los municipios por población
(padrón del INE, dato oficial) en vez de por demanda.

Las calculadoras (catálogo manual) entran siempre como candidatas en el espacio real.

Salida: trabajo/<lote>/radar.json
"""
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "lib"))
from catalogo import asignar_tema, catalogo  # noqa: E402
from fabrica_comun import FABRICA, RAIZ, arrancar, escribir_json, leer_json  # noqa: E402


def numero(x):
    x = (x or "").strip().replace(".", "").replace(",", ".").replace("%", "")
    if not x:
        return 0.0
    v = float(x)
    if v < 0:
        raise ValueError("negativo")
    return v


def leer_demanda(ruta: Path):
    filas, descartes = [], []
    with open(ruta, encoding="utf-8-sig", newline="") as f:
        r = csv.DictReader(f)
        cab = [c.strip().lower() for c in (r.fieldnames or [])]
        sc = "consultas principales" in cab
        if not sc and "consulta" not in cab:
            raise SystemExit(f"{ruta}: cabecera no reconocida {r.fieldnames}")
        for n, fila in enumerate(r, start=2):
            fila = {k.strip().lower(): (v or "") for k, v in fila.items() if k}
            try:
                if sc:
                    d = {"consulta": fila["consultas principales"], "impresiones": numero(fila.get("impresiones")),
                         "clics": numero(fila.get("clics")), "visitas": 0.0, "interes_trends": 0.0,
                         "fecha": "", "origen": "search_console"}
                else:
                    d = {"consulta": fila["consulta"], "impresiones": numero(fila.get("impresiones")),
                         "clics": numero(fila.get("clics")), "visitas": numero(fila.get("visitas")),
                         "interes_trends": numero(fila.get("interes_trends")), "fecha": fila.get("fecha", ""),
                         "origen": fila.get("origen", "")}
                if not d["consulta"].strip():
                    raise ValueError("consulta vacía")
                filas.append(d)
            except (ValueError, KeyError) as e:
                descartes.append({"linea": n, "motivo": str(e)})
    return filas, descartes


def main():
    esp, a = arrancar("e1")
    ruta = Path(a.demanda) if a.demanda else RAIZ / "data" / "demanda.csv"
    if not ruta.exists():
        esp.log("e1", "error", f"No existe {ruta}")
        esp.estacion("e1", "error")
        return 1
    filas, descartes = leer_demanda(ruta)
    temas = catalogo()
    pesos = esp.config["pesos_demanda"]
    por_tema, sin_tema = {}, {}
    for d in filas:
        t = asignar_tema(d["consulta"], temas)
        punt = sum(d[k] * pesos[k] for k in ("impresiones", "clics", "visitas", "interes_trends"))
        if t is None:
            sin_tema[d["consulta"]] = sin_tema.get(d["consulta"], 0) + punt
            continue
        e = por_tema.setdefault(t, {"tema": t, "categoria": temas[t]["categoria"], "puntuacion": 0.0, "consultas": []})
        e["puntuacion"] += punt
        e["consultas"].append(d["consulta"])
    criterio = "demanda"
    if not filas and esp.config.get("sin_demanda") == "poblacion":
        # Sin datos de búsquedas: ordena los municipios por su población oficial (padrón del INE).
        # Es un orden objetivo, no una estimación de demanda.
        criterio = "poblacion_padron_ine"
        for t in temas.values():
            if t.get("tipo") == "vivienda_municipio" and t.get("poblacion"):
                por_tema[t["id"]] = {"tema": t["id"], "categoria": "vivienda", "puntuacion": float(t["poblacion"]),
                                     "consultas": [], "criterio": criterio}
            elif t.get("tipo") == "vivienda_ccaa":
                # Comunidades: por delante de las provincias (resumen de varias provincias)
                por_tema[t["id"]] = {"tema": t["id"], "categoria": "vivienda", "puntuacion": 2.0,
                                     "consultas": [], "criterio": criterio}
            elif t.get("tipo") == "vivienda_provincia":
                # Las provincias van detrás de los municipios (sin población propia en el catálogo)
                por_tema[t["id"]] = {"tema": t["id"], "categoria": "vivienda", "puntuacion": 1.0,
                                     "consultas": [], "criterio": criterio}
    # Calculadoras: temas declarados a mano por el titular (temas_manuales.json). Siempre son candidatas; la demanda
    # de búsquedas, si la hay, sube su puntuación. Sin fórmula verificada el selector las bloquea (no gastan cupo).
    # (En el espacio real van siempre; un espacio de prueba o demo solo si su propio config.json lo pide.)
    real = esp.base.resolve() == FABRICA.resolve()
    siempre = (leer_json(esp.base / "config.json", {}) or {}).get("calculadoras", {}).get("siempre_candidatas", real)
    for t in temas.values():
        if siempre and t["categoria"] == "calculadoras" and t["id"] not in por_tema:
            por_tema[t["id"]] = {"tema": t["id"], "categoria": "calculadoras", "consultas": [], "criterio": "calculadora_declarada",
                                 "puntuacion": 1e12 if criterio == "poblacion_padron_ine" else 0.5}
    # Vivienda de Francia (communes, DVF) y EE. UU. (condados, ACS): candidatas en el espacio real, en tandas pequeñas
    # (lib/vivienda_intl.py: cada página necesita su texto redactado, así que no se acumulan encargos sin atender).
    if siempre:
        import vivienda_intl
        for t in vivienda_intl.candidatos_intl(temas, esp.registro()):
            if t["id"] not in por_tema:
                por_tema[t["id"]] = {"tema": t["id"], "categoria": "vivienda", "consultas": [], "criterio": "vivienda_intl_datos_oficiales",
                                     "puntuacion": t["peso"]}
    # Multiplicar lo que funciona: los temas de un tipo GANADOR (lib/rendimiento.py) suben de prioridad
    fac = {}
    try:
        from estado_panel import dashboard as _dash
        import rendimiento
        fac = rendimiento.factores(_dash(esp, esp.registro())[0].get("rendimiento") or {})
    except Exception as ex:  # sin datos o sin registro: sin factores
        esp.log("e1", "aviso", f"Rendimiento por tipo no disponible: {ex}")
    for e in por_tema.values():
        f_ = fac.get(temas[e["tema"]].get("tipo"), 1.0)
        if f_ != 1.0:
            e["puntuacion"] *= f_
            e["factor_tipo_ganador"] = f_
    lote = esp.nuevo_lote()
    salida = {
        "lote": lote, "criterio": criterio, "factores_tipo_ganador": fac, "fichero_demanda": str(ruta.relative_to(RAIZ)) if ruta.is_relative_to(RAIZ) else str(ruta),
        "filas_leidas": len(filas), "filas_descartadas": descartes,
        "temas": sorted(por_tema.values(), key=lambda x: -x["puntuacion"]),
        "consultas_sin_tema": [{"consulta": k, "puntuacion": v} for k, v in sorted(sin_tema.items(), key=lambda x: -x[1])],
    }
    escribir_json(esp.dir_lote(lote) / "radar.json", salida)
    esp.guardar_piezas([], lote)
    esp.log("e1", "info", f"Lote {lote}: {len(filas)} consultas, {len(por_tema)} temas con demanda, "
                          f"{len(sin_tema)} consultas sin tema, {len(descartes)} filas descartadas.")
    if criterio == "poblacion_padron_ine":
        esp.log("e1", "info", f"Sin datos de demanda: {len(por_tema)} municipios ordenados por población (padrón del INE).")
    elif not filas:
        esp.log("e1", "aviso", "data/demanda.csv está vacío: pega tus consultas de Search Console o Google Trends.")
    esp.estacion("e1", "ok", len(filas))
    return 0


if __name__ == "__main__":
    sys.exit(main())
