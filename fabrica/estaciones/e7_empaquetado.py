#!/usr/bin/env python3
"""Estación 7 · Aprobación y empaquetado.

Las piezas VERDES del robot (estación 6) se empaquetan solas (salvo pensiones/impuestos y salvo modo «manual»).
Las ÁMBAR quedan «aprobadas» por la máquina pero esperando TU decisión. Una ROJA ya salió rechazada y no admite
decisión. Cada decisión (tuya o del robot) queda en el historial de fabrica/registro.json. Esta estación lee data/aprobaciones.json (el fichero que exporta el panel,
fabrica/index.html → «Exportar decisiones») y aplica lo que hayas decidido:

  aprobar   copia la página y su ficha de fuentes a listas_para_publicar/<slug>/ (estado «empaquetada»).
            NO publica ni sube nada: eso lo haces tú.
  rechazar  la pieza sale del lote y su tema vuelve a la cola (fabrica/cola_devuelta.json) con tu comentario.
  cambios   igual, y el próximo encargo de redacción incluye tu comentario literal como instrucción.
  (nada)    la pieza sigue esperando; la estación no falla.

Formato: {"version":1, "generado":ISO, "demo":bool opcional, "decisiones":[{"id","slug","lote","titulo",
"decision":"aprobar"|"rechazar"|"cambios","comentario","fecha"}]}
Validación estricta: "demo": true -> se ignora el archivo entero (con aviso); versión desconocida o JSON inválido
-> aviso «error» y no se hace nada. La decisión se busca por (lote, slug); lotes/slugs desconocidos se ignoran
(y se cuentan). Con varias decisiones para la misma pieza gana la de fecha más reciente.
Es idempotente: una decisión ya aplicada no se vuelve a aplicar (la pieza ya no está «aprobada»).
"""
import datetime as dt
import hashlib
import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "lib"))
from fabrica_comun import arrancar, escribir_json, leer_json  # noqa: E402

DECISIONES = ("aprobar", "rechazar", "cambios")


def ruta_publicacion(p) -> str:
    import idiomas
    tipo = p.get("tipo")
    if tipo is None and p["categoria"] == "vivienda":  # piezas anteriores al campo «tipo»: se busca en el catálogo
        from catalogo import catalogo
        tipo = (catalogo().get(p["tema"]) or {}).get("tipo")
    return idiomas.ruta_publicacion(p["categoria"], p["slug"], p.get("idioma") or "es", tipo)


def parsear_fecha(s) -> dt.datetime:
    d = dt.datetime.fromisoformat(str(s).strip())
    return (d if d.tzinfo else d.replace(tzinfo=dt.timezone.utc)).astimezone(dt.timezone.utc)


def cargar_decisiones(esp):
    """Decisiones válidas de data/aprobaciones.json, o [] (con aviso) si el fichero no se puede usar."""
    ruta = esp.aprobaciones_p
    if not ruta.exists():
        return []  # normal: aún no has exportado decisiones
    try:
        datos = json.loads(ruta.read_text(encoding="utf-8"))
    except (ValueError, OSError) as e:
        esp.log("e7", "error", f"{ruta.name} no es JSON válido ({e}): no se aplica ninguna decisión")
        esp.aviso("error", f"data/aprobaciones.json no es un JSON válido ({e}). No se ha aplicado ninguna decisión.")
        return []
    if not isinstance(datos, dict):
        esp.log("e7", "error", f"{ruta.name}: formato inesperado")
        esp.aviso("error", "data/aprobaciones.json tiene un formato inesperado. No se ha aplicado ninguna decisión.")
        return []
    if datos.get("demo"):
        esp.log("e7", "aviso", f"{ruta.name} es de demostración («demo»: true): se ignora entero")
        esp.aviso("info", "data/aprobaciones.json es de demostración («demo»: true): se ignora entero. "
                          "Exporta las decisiones desde el panel con datos reales.")
        return []
    if datos.get("version") != 1:
        esp.log("e7", "error", f"{ruta.name}: versión desconocida {datos.get('version')!r}")
        esp.aviso("error", f"data/aprobaciones.json tiene una versión desconocida ({datos.get('version')!r}; se espera 1). "
                           "No se ha aplicado ninguna decisión.")
        return []
    lista = datos.get("decisiones")
    if not isinstance(lista, list):
        esp.log("e7", "error", f"{ruta.name}: falta la lista «decisiones»")
        esp.aviso("error", "data/aprobaciones.json no tiene la lista «decisiones». No se ha aplicado ninguna.")
        return []
    validas, malas = [], []
    for n, d in enumerate(lista, 1):
        try:
            if not isinstance(d, dict):
                raise ValueError("no es un objeto")
            if not isinstance(d.get("lote"), str) or not d["lote"] or not isinstance(d.get("slug"), str) or not d["slug"]:
                raise ValueError("faltan «lote» o «slug»")
            if d.get("decision") not in DECISIONES:
                raise ValueError(f"decisión desconocida {d.get('decision')!r}")
            com = d.get("comentario") or ""
            if not isinstance(com, str):
                raise ValueError("«comentario» no es texto")
            validas.append({"lote": d["lote"], "slug": d["slug"], "decision": d["decision"], "comentario": com,
                            "fecha": str(d.get("fecha")), "_t": parsear_fecha(d.get("fecha")), "_n": n})
        except (ValueError, TypeError) as e:
            malas.append(f"n.º {n}: {e}")
    if malas:
        esp.log("e7", "error", f"{len(malas)} decisiones con formato inválido ignoradas: " + "; ".join(malas[:5]))
        esp.aviso("error", f"data/aprobaciones.json: {len(malas)} decisiones con formato inválido ignoradas (" + "; ".join(malas[:5]) + ").")
    return validas


def ficha_paquete(esp, p, d, dec):
    datos = leer_json(d / "datos.json")
    f = datos["ficha"]
    html = (d / "index.html").read_bytes()
    if datos.get("calculadora"):  # calculadora: la fuente es la de su fórmula (y los ficheros oficiales, si usa datos)
        cal = datos["calculadora"]
        periodo = datos.get("periodo_datos") or "no_aplica"
        fuentes = sorted({cal["url_fuente"]} | {fu["url"] for fu in datos.get("fuentes_datos") or []})
    else:
        periodo = f["periodo"]
        fuentes = sorted({f[k]["url"] for k in f if k.startswith("fuente_") and isinstance(f[k], dict)})
    return {
        "pieza": p["id"], "tema": p["tema"], "categoria": p["categoria"], "slug": p["slug"], "titulo": p["titulo"],
        "idioma": p.get("idioma", "es"), "pais": p.get("pais", "ES"),
        "ruta_publicacion": ruta_publicacion(p),
        "periodo_datos": periodo,
        "fuentes": fuentes,
        "redaccion": leer_json(d / "redaccion_meta.json"),
        "calidad": leer_json(d / "calidad.json"),
        "sha256": hashlib.sha256(html).hexdigest(),
        "semaforo": p.get("semaforo"),
        "aprobacion": {"fecha": dec["fecha"], "comentario": dec["comentario"],
                       "por": "robot" if dec.get("automatica") else "titular"},
        "publicado": False,
    }


def main():
    esp, a = arrancar("e7")
    decisiones = cargar_decisiones(esp)
    # Una sola decisión por pieza: la de fecha más reciente (a igualdad, la que aparece después en el fichero)
    ganadoras = {}
    for dec in sorted(decisiones, key=lambda x: (x["_t"], x["_n"])):
        ganadoras[(dec["lote"], dec["slug"])] = dec
    por_lote = {lote: esp.piezas(lote) for lote in esp.lotes()}
    conocidas = {(lote, p["slug"]) for lote, ps in por_lote.items() for p in ps}
    # Las piezas devueltas salen del lote pero quedan en el registro: su decisión ya se aplicó, no es desconocida
    devueltas = {(r.get("lote"), r.get("slug")) for r in esp.registro() if r.get("estado") == "devuelta"}
    ya_devueltas = [k for k in ganadoras if k not in conocidas and k in devueltas]
    desconocidas = [k for k in ganadoras if k not in conocidas and k not in devueltas]
    if desconocidas:
        esp.log("e7", "aviso", f"{len(desconocidas)} decisiones de lotes/piezas desconocidos ignoradas: "
                               + ", ".join(f"{l}/{s}" for l, s in desconocidas[:5]))
        esp.aviso("info", f"{len(desconocidas)} decisiones de data/aprobaciones.json se refieren a lotes o páginas que "
                          "no existen aquí y se han ignorado.")
    # Semáforo del robot (config "aprobacion": "semaforo"): SOLO las piezas VERDES se aprueban solas, y nunca las de
    # una categoría que exige tu OK (pensiones, impuestos). Las ÁMBAR esperan tu decisión. Tu decisión manda.
    siempre_ambar = set(esp.config.get("robot", {}).get("siempre_ambar", ["pensiones", "impuestos"]))
    if esp.config.get("aprobacion") in ("semaforo", "automatica"):
        ahora = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        for lote, piezas in por_lote.items():
            for p in piezas:
                if (p["estado"] == "aprobada" and (lote, p["slug"]) not in ganadoras and p.get("semaforo") == "verde"
                        and p.get("categoria") not in siempre_ambar):
                    ganadoras[(lote, p["slug"])] = {"lote": lote, "slug": p["slug"], "decision": "aprobar", "fecha": ahora,
                                                    "comentario": "Aprobada por el robot: todas las comprobaciones en verde",
                                                    "automatica": True}
    cola = leer_json(esp.cola_p, [])
    n_empaq = n_dev = 0
    ya_aplicadas = len(ya_devueltas)
    for lote, piezas in por_lote.items():
        cambios_lote = False
        for p in list(piezas):
            dec = ganadoras.get((lote, p["slug"]))
            if not dec:
                continue
            if p["estado"] != "aprobada":
                ya_aplicadas += 1  # ya empaquetada/devuelta (decisión aplicada en una pasada anterior) u otro estado
                continue
            d = esp.trabajo / lote / p["id"]
            if not p.get("semaforo") or p["semaforo"] == "rojo":
                # Sin veredicto del robot no hay decisión posible (nada se publica sin pasar por él)
                esp.log("e7", "error", f"{p['slug']}: sin veredicto del robot; se ignora la decisión")
                continue
            entrada = {"fecha": dec["fecha"], "decision": dec["decision"], "comentario": dec["comentario"]}
            p["comentarios_usuario"] = (p.get("comentarios_usuario") or []) + [entrada]
            p["decision"] = dec["decision"]
            cambios_lote = True
            if dec["decision"] == "aprobar":
                dst = esp.listas / p["slug"]
                dst.mkdir(parents=True, exist_ok=True)
                shutil.copy2(d / "index.html", dst / "index.html")
                escribir_json(dst / "ficha.json", ficha_paquete(esp, p, d, dec))
                p["estado"], p["estacion"] = "empaquetada", "e7"
                n_empaq += 1
                quien = "por el robot (verde)" if dec.get("automatica") else "por ti"
                esp.log("e7", "ok", f"{p['slug']} aprobada {quien}: copiada a {dst.relative_to(esp.listas.parent)} (sin publicar)")
            else:
                huella = None
                ruta_txt = esp.redaccion / f"{p['slug']}.md"
                if ruta_txt.exists():
                    huella = hashlib.sha256(ruta_txt.read_bytes()).hexdigest()
                previa = next((c for c in cola if c["tema"] == p["tema"]), None)
                cola = [c for c in cola if c["tema"] != p["tema"]]
                cola.append({
                    "tema": p["tema"], "categoria": p["categoria"], "slug": p["slug"], "titulo": p["titulo"],
                    "comentarios_usuario": p["comentarios_usuario"],
                    "textos_devueltos": sorted(set((p.get("textos_devueltos") or []) + ((previa or {}).get("textos_devueltos") or [])
                                                   + ([huella] if huella else []))),
                    "devuelta_el": dec["fecha"],
                })
                p["estado"], p["estacion"] = "devuelta", "e7"
                piezas.remove(p)  # sale del lote; el tema vuelve a la cola
                n_dev += 1
                esp.log("e7", "aviso", f"{p['slug']} devuelta ({dec['decision']}): el tema vuelve a la cola con tu comentario")
            esp.anotar_registro(p, {"fecha": dec["fecha"], "evento": "decision",
                                    "por": "robot" if dec.get("automatica") else "titular", "decision": dec["decision"],
                                    "semaforo": p.get("semaforo"), "comentario": dec["comentario"]})
        if cambios_lote:
            esp.guardar_piezas(piezas, lote)
    if n_dev:
        escribir_json(esp.cola_p, cola)
    if ya_aplicadas:
        esp.log("e7", "info", f"{ya_aplicadas} decisiones ya aplicadas antes: se ignoran")
    esperando = [p for ps in por_lote.values() for p in ps if p["estado"] == "aprobada"]
    if esperando:
        esp.log("e7", "info", f"{len(esperando)} páginas esperan tu OK (fabrica/aprobar.py lista)")
    esp.estacion("e7", "ok", n_empaq)
    return 0


if __name__ == "__main__":
    sys.exit(main())
