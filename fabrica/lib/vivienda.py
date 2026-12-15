"""Acceso a los datos oficiales de vivienda para la fábrica. Solo lee data/*.json (ya validados)."""
from __future__ import annotations

from functools import lru_cache

from fabrica_comun import RAIZ, leer_json

DATA = RAIZ / "data"


def orden(p):
    return (int(p[:4]), int(p[-1]))


def desplazar(p, n):
    a, t = int(p[:4]), int(p[-1])
    k = a * 4 + (t - 1) - n
    return f"{k // 4}T{k % 4 + 1}"


@lru_cache(maxsize=1)
def cargar():
    vt = leer_json(DATA / "vivienda_valor_tasado.json")
    su = leer_json(DATA / "vivienda_suelo.json")
    vm = leer_json(DATA / "vivienda_valor_tasado_municipios.json")
    te = leer_json(DATA / "territorio.json")

    def series(tabla, clave="zona"):
        return {s[clave]: {o["periodo"]: o for o in s["observaciones"]} for s in tabla["series"]}

    return {
        "vt": {k: series(t) for k, t in vt["tablas"].items()},
        "vt_fuente": {k: t["fuente"] for k, t in vt["tablas"].items()},
        "su": {k: series(t) for k, t in su["tablas"].items()},
        "su_fuente": {k: t["fuente"] for k, t in su["tablas"].items()},
        "vm": series(vm["tablas"]["total"], "municipio"),
        "vm_fuente": vm["tablas"]["total"]["fuente"],
        "vm_nombres": {s["municipio"]: s["nombre_ine"] for s in vm["tablas"]["total"]["series"]},
        "zonas": {z["id"]: z for z in te["zonas"]},
        "munis": {m["codigo"]: m for m in te["tablas"]["poblacion"]["municipios"]},
        "pob_fuente": te["tablas"]["poblacion"]["fuente"],
        "ultimo_vt": vt["ultimo_periodo"], "ultimo_su": su["ultimo_periodo"], "tramos": su["tramos"],
    }


def valor(serie, p):
    o = (serie or {}).get(p)
    return None if not o else o.get("valor")


def var(serie, p, n):
    a, b = valor(serie, p), valor(serie, desplazar(p, n))
    if a is None or b is None or b == 0:
        return None
    return round((a / b - 1) * 100 + (1e-9 if a >= b else -1e-9), 1)


def id_vt(zid):
    z = cargar()["zonas"].get(zid, {})
    return z.get("equivale_a", zid)


def id_suelo(zid):
    r = id_vt(zid)
    return "CEML" if r in ("CA18", "CA19") else r


def provincias_vt():
    """Las 52 provincias como entidades con serie propia (uniprovinciales -> fila de comunidad)."""
    D = cargar()
    vistos, out = set(), []
    for zid, z in D["zonas"].items():
        if z["tipo"] == "provincia":
            r = id_vt(zid)
            if r not in vistos:
                vistos.add(r)
                out.append((zid, r))
    return out


def ranking(valores: dict[str, float | None]) -> dict[str, int]:
    con = sorted(((v, k) for k, v in valores.items() if v is not None), key=lambda x: (-x[0], x[1]))
    return {k: i + 1 for i, (_, k) in enumerate(con)}


def ficha_zona(zona: str) -> dict:
    """Recorte de datos de una zona ('P18' o 'M18017') con TODAS las cifras que la página puede citar."""
    D = cargar()
    p = D["ultimo_vt"]
    es_muni = zona.startswith("M")
    if es_muni:
        cod = zona[1:]
        m = D["munis"][cod]
        serie = D["vm"][cod]
        fuente_vt = D["vm_fuente"]
        prov = m["provincia"]
        tramo = m["tramo_suelo"]
    else:
        serie = D["vt"]["total"][id_vt(zona)]
        fuente_vt = D["vt_fuente"]["total"]
        prov = zona
        tramo = None
    esp = D["vt"]["total"]["ES"]
    obs = sorted(serie.values(), key=lambda o: orden(o["periodo"]))
    publicados = [o for o in obs if o["valor"] is not None]
    actual = valor(serie, p)
    maximo = max(publicados, key=lambda o: o["valor"]) if publicados else None

    # posiciones
    vals_prov = {r: valor(D["vt"]["total"][r], p) for _, r in provincias_vt()}
    rk_prov = ranking(vals_prov)
    vals_muni = {c: valor(s, p) for c, s in D["vm"].items()}
    rk_muni = ranking(vals_muni)
    vals_muni_prov = {c: v for c, v in vals_muni.items() if c[:2] == prov[1:]}
    rk_muni_prov = ranking(vals_muni_prov)

    ficha = {
        "zona": zona, "es_municipio": es_muni,
        "nombre": D["vm_nombres"][zona[1:]] if es_muni else D["zonas"][zona]["nombre"],
        "provincia": prov, "nombre_provincia": D["zonas"][prov]["nombre"],
        "periodo": p,
        "valor_tasado": {"periodo": p, "valor": actual},
        "var_trimestral": {"periodo": p, "valor": var(serie, p, 1)},
        "var_anual": {"periodo": p, "valor": var(serie, p, 4)},
        "var_5_anos": {"periodo": p, "valor": var(serie, p, 20), "desde": desplazar(p, 20)},
        "var_10_anos": {"periodo": p, "valor": var(serie, p, 40), "desde": desplazar(p, 40)},
        "espana": {"periodo": p, "valor": valor(esp, p)},
        "espana_var_anual": {"periodo": p, "valor": var(esp, p, 4)},
        "diferencia_espana_pct": {"periodo": p, "valor": None if actual is None else round((actual / valor(esp, p) - 1) * 100, 1)},
        "maximo_historico": {"periodo": maximo["periodo"], "valor": maximo["valor"]} if maximo else None,
        "primer_dato": {"periodo": publicados[0]["periodo"], "valor": publicados[0]["valor"]} if publicados else None,
        "serie": [{"periodo": o["periodo"], "valor": o["valor"]} for o in obs if orden(o["periodo"]) >= orden(desplazar(p, 39))],
        "serie_espana": [{"periodo": q, "valor": valor(esp, q)} for q in sorted(esp, key=orden) if orden(q) >= orden(desplazar(p, 39))],
        "fuente_vt": fuente_vt,
    }
    if es_muni:
        ficha["tasaciones"] = {"periodo": p, "valor": serie.get(p, {}).get("tasaciones")}
        ficha["posicion_municipios"] = {"periodo": p, "valor": rk_muni.get(zona[1:]), "de": len(rk_muni)}
        ficha["posicion_en_provincia"] = {"periodo": p, "valor": rk_muni_prov.get(zona[1:]), "de": len(rk_muni_prov)}
        ficha["poblacion"] = dict(D["munis"][zona[1:]]["poblacion"])
        ficha["fuente_poblacion"] = D["pob_fuente"]
        ficha["valor_provincia"] = {"periodo": p, "valor": valor(D["vt"]["total"][id_vt(prov)], p)}
        ficha["diferencia_provincia_pct"] = {"periodo": p, "valor": None if actual is None or ficha["valor_provincia"]["valor"] is None
                                             else round((actual / ficha["valor_provincia"]["valor"] - 1) * 100, 1)}
    elif zona.startswith("CA"):
        # Comunidad autónoma con varias provincias: posición entre comunidades y sus provincias una a una
        ficha["es_ccaa"] = True
        ficha["nombre_provincia"] = None
        vals_ca = {z: valor(D["vt"]["total"].get(z), p) for z, zz in D["zonas"].items() if zz["tipo"] == "ccaa"}
        rk_ca = ranking(vals_ca)
        ficha["posicion_ccaa"] = {"periodo": p, "valor": rk_ca.get(zona), "de": len(rk_ca)}
        provs = []
        for c in D["zonas"][zona]["provincias"]:
            pz = f"P{c}"
            sp = D["vt"]["total"].get(id_vt(pz), {})
            provs.append({"zona": pz, "nombre": D["zonas"][pz]["nombre"], "valor": valor(sp, p), "var_anual": var(sp, p, 4),
                          "posicion_provincias": rk_prov.get(id_vt(pz))})
        ficha["provincias_ccaa"] = {"periodo": p, "de_provincias": len(rk_prov),
                                    "lista": sorted(provs, key=lambda x: -(x["valor"] or 0))}
        cods = set(D["zonas"][zona]["provincias"])
        ficha["municipios_con_dato"] = {"periodo": p, "valor": sum(1 for c, v in vals_muni.items() if c[:2] in cods and v is not None)}
        for k in ("hasta5", "mas5"):
            ficha[f"valor_{k}"] = {"periodo": p, "valor": valor(D["vt"][k].get(zona), p)}
        ficha["fuente_vt_antiguedad"] = [D["vt_fuente"]["hasta5"], D["vt_fuente"]["mas5"]]
    else:
        ficha["posicion_provincias"] = {"periodo": p, "valor": rk_prov.get(id_vt(zona)), "de": len(rk_prov)}
        ficha["municipios_con_dato"] = {"periodo": p, "valor": len(vals_muni_prov)}
        for k in ("hasta5", "mas5"):
            ficha[f"valor_{k}"] = {"periodo": p, "valor": valor(D["vt"][k].get(id_vt(zona)), p)}
        ficha["fuente_vt_antiguedad"] = [D["vt_fuente"]["hasta5"], D["vt_fuente"]["mas5"]]

    # suelo: provincia (total y tramo del municipio si procede), con último dato disponible
    ps = D["ultimo_su"]
    sid = id_suelo(prov)
    for clave, t in (("suelo_total", "total"), ("suelo_tramo", tramo)):
        if not t:
            continue
        s = D["su"][t].get(sid, {})
        ult = next((o for o in sorted(s.values(), key=lambda o: orden(o["periodo"]), reverse=True) if o["valor"] is not None), None)
        ficha[clave] = {"periodo": ult["periodo"], "valor": ult["valor"], "zona": sid, "tramo": t,
                        "nombre_tramo": D["tramos"].get(t, "Todos los tamaños"),
                        "var_anual": var(s, ult["periodo"], 4), "ultimo_publicado": ps} if ult else None
        ficha[f"fuente_{clave}"] = D["su_fuente"][t]
    tr = D["su"]["transacciones"].get(sid, {})
    ficha["transacciones_suelo"] = {"periodo": ps, "valor": valor(tr, ps)}
    ficha["fuente_transacciones"] = D["su_fuente"]["transacciones"]
    return ficha


def cifras_citables(ficha: dict) -> list[float]:
    """Todos los números de la ficha (valores, variaciones, posiciones, años de periodos)."""
    out = []

    def rec(x, clave=""):
        if isinstance(x, dict):
            if clave.startswith("fuente"):
                return
            for k, v in x.items():
                rec(v, k)
        elif isinstance(x, list):
            for v in x:
                rec(v, clave)
        elif isinstance(x, bool):
            return
        elif isinstance(x, (int, float)):
            out.append(float(x))
            if clave in ("valor",) and x < 0:
                out.append(float(-x))  # "baja un 3,6 %" se escribe sin signo
        elif isinstance(x, str) and len(x) == 6 and x[4] == "T":
            out.extend([float(x[:4]), float(x[-1])])
    rec(ficha)
    # magnitudes derivadas que el texto puede expresar: valor absoluto de diferencias
    for k in ("diferencia_espana_pct", "diferencia_provincia_pct", "var_anual", "var_trimestral", "var_5_anos", "var_10_anos", "espana_var_anual"):
        v = (ficha.get(k) or {}).get("valor")
        if v is not None:
            out.append(abs(v))
    if ficha.get("poblacion"):
        out.append(float(ficha["poblacion"]["periodo"][:4]))
    for pr in (ficha.get("provincias_ccaa") or {}).get("lista", []):
        if pr.get("var_anual") is not None:
            out.append(abs(pr["var_anual"]))
    return out
