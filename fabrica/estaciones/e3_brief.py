#!/usr/bin/env python3
"""Estación 3 · Brief.

Para cada pieza define QUÉ DATO ÚNICO aporta. Sin dato propio, la pieza se rechaza aquí.
  - Vivienda: la zona debe tener valor tasado publicado en el último trimestre y, además,
    al menos dos rasgos propios calculables (posición, evolución, diferencia con España...).
  - Calculadoras: exige su fórmula registrada en formulas_calculadoras.json (fuente, URL y ≥5 casos de prueba).
  - Pensiones / impuestos: exige que sus datos oficiales estén cargados en data/. Si no lo
    están, se rechaza indicando qué falta (no se inventan cifras ni fórmulas).
Salida: trabajo/<lote>/<pieza>/brief.json
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "lib"))
import calculadoras as calc  # noqa: E402
import vivienda as V  # noqa: E402
from catalogo import catalogo  # noqa: E402
from fabrica_comun import RAIZ, activas, arrancar, escribir_json, fmt_num, rechazar  # noqa: E402


def rasgos_vivienda(f):
    """Lista de afirmaciones con dato que hacen única la página (se pasan al redactor)."""
    r = []
    p = V.cargar()
    nom = f["nombre"]
    if f.get("posicion_provincias", {}).get("valor"):
        r.append(f"{nom} ocupa el puesto {f['posicion_provincias']['valor']} de {f['posicion_provincias']['de']} provincias por valor tasado.")
    if f.get("posicion_ccaa", {}).get("valor"):
        r.append(f"{nom} ocupa el puesto {f['posicion_ccaa']['valor']} de {f['posicion_ccaa']['de']} comunidades y ciudades autónomas por valor tasado.")
    lp = [x for x in (f.get("provincias_ccaa") or {}).get("lista", []) if x["valor"] is not None]
    if len(lp) >= 2:
        r.append(f"Su provincia con mayor valor tasado es {lp[0]['nombre']} ({fmt_num(lp[0]['valor'], 1)} €/m²) y la de menor, "
                 f"{lp[-1]['nombre']} ({fmt_num(lp[-1]['valor'], 1)} €/m²).")
    if f.get("posicion_municipios", {}).get("valor"):
        r.append(f"{nom} ocupa el puesto {f['posicion_municipios']['valor']} de {f['posicion_municipios']['de']} municipios de más de 25.000 habitantes con dato.")
    if f.get("posicion_en_provincia", {}).get("de", 0) > 1:
        r.append(f"Dentro de su provincia es el {f['posicion_en_provincia']['valor']}.º de {f['posicion_en_provincia']['de']} municipios con dato.")
    for k, txt in (("var_anual", "en un año"), ("var_5_anos", "en cinco años"), ("var_10_anos", "en diez años")):
        v = f[k]["valor"]
        if v is not None:
            r.append(f"El valor tasado ha variado un {fmt_num(v, 1)} % {txt}.")
    d = f["diferencia_espana_pct"]["valor"]
    if d is not None:
        r.append(f"Está un {fmt_num(abs(d), 1)} % {'por encima' if d >= 0 else 'por debajo'} de la media nacional.")
    if f.get("diferencia_provincia_pct", {}).get("valor") is not None:
        dp = f["diferencia_provincia_pct"]["valor"]
        r.append(f"Está un {fmt_num(abs(dp), 1)} % {'por encima' if dp >= 0 else 'por debajo'} de la media de su provincia.")
    mx = f.get("maximo_historico")
    if mx:
        r.append("El último dato es el máximo de la serie." if mx["periodo"] == f["periodo"]
                 else f"El máximo de la serie fue {fmt_num(mx['valor'], 1)} €/m² en {mx['periodo']}.")
    return r


def main():
    esp, a = arrancar("e3")
    d = esp.dir_lote(a.lote)
    piezas = esp.piezas(d.name)
    temas = catalogo()
    n_ok = 0
    for p in activas(piezas):
        t = temas[p["tema"]]
        p["estacion"] = "e3"
        if t["categoria"] == "vivienda":
            f = V.ficha_zona(t["zona"])
            if f["valor_tasado"]["valor"] is None:
                rechazar(p, "e3", f"Sin dato propio: la fuente no publica valor tasado de {t['nombre_zona']} en {f['periodo']}.")
            else:
                rasgos = rasgos_vivienda(f)
                if len(rasgos) < 2:
                    rechazar(p, "e3", "Sin dato propio suficiente (menos de dos rasgos calculables).")
                else:
                    brief = {
                        "pieza": p["id"], "tema": t["id"], "tipo": t["tipo"], "zona": t["zona"], "slug": t["slug"],
                        "titulo_provisional": f"Precio de la vivienda en {t['nombre_zona']}: valor por m² y suelo urbano",
                        "dato_unico": rasgos,
                        "periodo": f["periodo"],
                        "angulo": "Explicar con cifras oficiales cómo está el valor por m² en la zona frente a España"
                                  + (" y su provincia" if t["tipo"] == "vivienda_municipio" else "")
                                  + (" y cómo se reparte entre sus provincias" if t["tipo"] == "vivienda_ccaa" else "")
                                  + ", cómo ha evolucionado y qué indica el suelo urbano.",
                    }
                    escribir_json(d / p["id"] / "brief.json", brief)
                    p["titulo"] = brief["titulo_provisional"]
                    n_ok += 1
        elif t["categoria"] == "calculadoras":
            f = calc.formula(t.get("formula"))
            fallos = calc.validar_registro(f, t.get("formula") or "?")
            if fallos:
                rechazar(p, "e3", "Sin fórmula verificada: " + "; ".join(fallos))
            else:
                periodo = "no_aplica"
                if f.get("usa_datos"):
                    periodo = V.cargar()["ultimo_vt"]
                brief = {"pieza": p["id"], "tema": t["id"], "tipo": t["tipo"], "formula": f["id"], "slug": t["slug"],
                         "titulo_provisional": t["titulo_provisional"], "periodo": periodo,
                         "dato_unico": [f"Fórmula: {f['formula']}", f"Fuente ({f['tipo_fuente']}): {f['fuente']}",
                                        f"Comprobada con {len(f['casos_prueba'])} casos de prueba el {f['verificado_el']}."],
                         "angulo": f["descripcion"]}
                escribir_json(d / p["id"] / "brief.json", brief)
                p["titulo"] = brief["titulo_provisional"]
                n_ok += 1
        else:
            faltan = [x for x in t.get("requiere_datos", []) if not (RAIZ / "data" / x).exists()]
            if faltan:
                rechazar(p, "e3", "Sin dato propio verificable: faltan datos oficiales cargados (" + ", ".join(faltan) +
                         ") y su fórmula debe verificarse contra BOE/AEAT antes de producir la pieza.")
            else:
                escribir_json(d / p["id"] / "brief.json", {"pieza": p["id"], "tema": t["id"], "tipo": t["tipo"],
                                                            "requiere_formula": t["requiere_formula"], "dato_unico": []})
                n_ok += 1
        if p["estado"] == "rechazada":
            esp.log("e3", "aviso", f"{p['slug']} rechazada: {p['motivo']}")
        esp.anotar_registro(p)
    esp.guardar_piezas(piezas, d.name)
    esp.log("e3", "info", f"Briefs listos: {n_ok}")
    esp.estacion("e3", "ok", n_ok)
    return 0


if __name__ == "__main__":
    sys.exit(main())
