"""Precio estimado de una vivienda = m² × valor tasado medio (€/m²) del ámbito más concreto con dato.

Fuente: Ministerio de Vivienda y Agenda Urbana, Estadística de Valor Tasado de Vivienda (datos descargados en data/):
  data/vivienda_valor_tasado.json (España, comunidades y provincias; total y por antigüedad) y
  data/vivienda_valor_tasado_municipios.json (municipios de más de 25.000 habitantes).
https://www.mivau.gob.es/el-ministerio/observatorios-y-estadisticas/estadisticas/valor-tasado-vivienda

Orden de ámbitos: municipio → provincia → comunidad → España. Con antigüedad (hasta 5 años / más de 5) solo hay dato
de provincia, comunidad y España: si el ámbito elegido no tiene dato para esa antigüedad se usa el siguiente más amplio.
Las provincias uniprovinciales (p. ej. Madrid) comparten serie con su comunidad.
"""
import json
from functools import lru_cache
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data"


@lru_cache(maxsize=1)
def _datos():
    vt = json.loads((DATA / "vivienda_valor_tasado.json").read_text(encoding="utf-8"))
    vm = json.loads((DATA / "vivienda_valor_tasado_municipios.json").read_text(encoding="utf-8"))
    te = json.loads((DATA / "territorio.json").read_text(encoding="utf-8"))
    tablas = {k: {s["zona"]: {o["periodo"]: o["valor"] for o in s["observaciones"]} for s in t["series"]}
              for k, t in vt["tablas"].items()}
    muni = {s["municipio"]: {o["periodo"]: o["valor"] for o in s["observaciones"]} for s in vm["tablas"]["total"]["series"]}
    zonas = {z["id"]: z for z in te["zonas"]}
    return {"tablas": tablas, "muni": muni, "zonas": zonas, "ultimo": vt["ultimo_periodo"]}


def ultimo_periodo():
    return _datos()["ultimo"]


def _candidatos(d, ccaa, provincia, municipio):
    c = []
    if municipio:
        c.append(("municipio", municipio, d["muni"].get(municipio), None))
    if provincia:
        z = d["zonas"][provincia]
        c.append(("provincia", provincia, None, z.get("equivale_a", provincia)))
    if ccaa:
        c.append(("ccaa", ccaa, None, ccaa))
    c.append(("nacional", "ES", None, "ES"))
    return c


def detalle(m2, ccaa="", provincia="", municipio="", antiguedad="total", periodo=None):
    if not (m2 > 0 and antiguedad in ("total", "hasta5", "mas5")):
        raise ValueError("entrada fuera de rango")
    d = _datos()
    periodo = periodo or d["ultimo"]
    for tipo, ident, serie_muni, serie_id in _candidatos(d, ccaa, provincia, municipio):
        if tipo == "municipio":
            valor = serie_muni.get(periodo) if antiguedad == "total" and serie_muni else None
        else:
            valor = d["tablas"][antiguedad].get(serie_id, {}).get(periodo)
        if valor is not None:
            return {"precio": m2 * valor, "valor_m2": valor, "ambito_tipo": tipo, "ambito_id": serie_id or ident,
                    "periodo": periodo, "antiguedad_usada": antiguedad}
    raise ValueError("sin dato para el ámbito elegido")


def calcular(m2, ccaa="", provincia="", municipio="", antiguedad="total", periodo=None):
    """Precio estimado en euros."""
    return detalle(m2, ccaa, provincia, municipio, antiguedad, periodo)["precio"]
