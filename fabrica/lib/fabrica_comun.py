"""Utilidades comunes de la fábrica: rutas, configuración, estado (para el panel), registro, pausa.

Diseño:
- Cada estación es un script independiente que lee lo que dejó la anterior en trabajo/<lote>/
  y escribe su resultado. Ninguna estación hace bucles indefinidos ni llamadas de red.
- fabrica/estado.json  -> lo que ve el panel (Fase 3): estaciones, piezas, contadores, registro, ia, cola,
  avisos, dashboard... (lo completa estado_panel.py). fabrica/estado.js es el mismo JSON como
  `window.ESTADO_FABRICA = {...};` para que fabrica/index.html lo lea abriéndolo con doble clic (sin servidor).
- fabrica/registro.json -> historial permanente de piezas (para límites diarios y duplicados).
- Pausa: si existe fabrica/PAUSA (o estado.pausado = true) ninguna estación arranca.
"""
from __future__ import annotations

import datetime as dt
import json
import os
import re
import sys
from pathlib import Path

FABRICA = Path(__file__).resolve().parent.parent
RAIZ = FABRICA.parent
sys.path.insert(0, str(RAIZ / "scripts"))

ESTACIONES = [
    ("e1", "Radar de demanda"),
    ("e2", "Selector"),
    ("e3", "Brief"),
    ("e4", "Datos"),
    ("e5", "Construcción"),
    ("e6", "Control de calidad"),
    ("e7", "Empaquetado"),
]
CATEGORIAS = ("vivienda", "pensiones", "impuestos", "calculadoras")
MAX_REGISTRO = 300
MAX_AVISOS = 40


def ahora() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def hoy() -> str:
    return os.environ.get("FABRICA_HOY") or dt.date.today().isoformat()


def leer_json(p: Path, defecto=None):
    if not p.exists():
        return defecto
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def fusionar(base: dict, sobre: dict) -> dict:
    """Mezcla recursiva de diccionarios (lo de `sobre` manda). Para el config.json propio de un espacio de prueba."""
    out = dict(base)
    for k, v in sobre.items():
        out[k] = fusionar(out[k], v) if isinstance(v, dict) and isinstance(out.get(k), dict) else v
    return out


def js_seguro(obj) -> str:
    """JSON apto para incrustar en un <script>/.js: sin «</» y sin los separadores U+2028/U+2029."""
    t = json.dumps(obj, ensure_ascii=False, indent=1)
    return t.replace("</", "<\\/").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")


def escribir_texto(p: Path, texto: str) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(p.suffix + ".tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(texto)
    os.replace(tmp, p)


def escribir_json(p: Path, obj) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(p.suffix + ".tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
        f.write("\n")
    os.replace(tmp, p)  # escritura atómica: el panel nunca lee un fichero a medias


class Espacio:
    """Directorio de trabajo de la fábrica. Por defecto fabrica/; el modo demo y los tests usan otro."""

    def __init__(self, base: Path | None = None):
        self.base = Path(base or os.environ.get("FABRICA_ESPACIO") or FABRICA)
        self.trabajo = self.base / "trabajo"
        self.estado_p = self.base / "estado.json"
        self.estado_js_p = self.base / "estado.js"
        self.registro_p = self.base / "registro.json"
        self.pausa_p = self.base / "PAUSA"
        self.ia_uso_p = self.base / "ia_uso.json"
        self.cola_p = self.base / "cola_devuelta.json"
        self.config = leer_json(FABRICA / "config.json")
        if self.base.resolve() != FABRICA.resolve() and (self.base / "config.json").exists():
            # un espacio de prueba puede sobrescribir parámetros (p. ej. topes de IA pequeños)
            self.config = fusionar(self.config, leer_json(self.base / "config.json"))
        # Entradas/salidas de la aprobación humana. En el espacio real viven en data/ y en la raíz del
        # proyecto; en cualquier otro espacio (demo, tests) dentro del propio espacio.
        real = self.base.resolve() == FABRICA.resolve()
        self.datos = RAIZ / "data" if real else self.base / "data"
        self.aprobaciones_p = self.datos / "aprobaciones.json"
        self.publicadas_p = self.datos / "publicadas.csv"
        self.visitas_p = self.datos / "visitas.csv"
        self.listas = RAIZ / "listas_para_publicar" if real else self.base / "listas_para_publicar"
        self.redaccion = Path(os.environ.get("FABRICA_REDACCION") or FABRICA / "redaccion")
        self.encargos = self.base / "encargos"

    # ---------- lotes ----------
    def lote_actual(self) -> str | None:
        p = self.trabajo / "ACTUAL"
        return p.read_text().strip() if p.exists() else None

    def nuevo_lote(self) -> str:
        n = 1
        while (self.trabajo / f"{hoy()}_{n:02d}").exists():
            n += 1
        lote = f"{hoy()}_{n:02d}"
        (self.trabajo / lote).mkdir(parents=True)
        (self.trabajo / "ACTUAL").write_text(lote)
        return lote

    def dir_lote(self, lote: str | None = None) -> Path:
        lote = lote or self.lote_actual()
        if not lote:
            raise SystemExit("No hay lote en curso: ejecuta primero la estación 1 (radar).")
        return self.trabajo / lote

    # ---------- piezas del lote ----------
    def piezas(self, lote=None) -> list[dict]:
        return leer_json(self.dir_lote(lote) / "piezas.json", [])

    def guardar_piezas(self, piezas, lote=None) -> None:
        escribir_json(self.dir_lote(lote) / "piezas.json", piezas)
        self.sincronizar_estado(piezas)

    def lotes(self) -> list[str]:
        if not self.trabajo.exists():
            return []
        return sorted(d.name for d in self.trabajo.iterdir() if d.is_dir() and (d / "piezas.json").exists())

    # ---------- registro histórico ----------
    def registro(self) -> list[dict]:
        return leer_json(self.registro_p, [])

    CAMPOS_REGISTRO = ("id", "tema", "slug", "categoria", "titulo", "estado", "motivo", "lote", "fecha",
                       "fecha_qc", "aprobada_qc", "decision", "comentarios_usuario", "semaforo", "idioma", "pais")

    def anotar_registro(self, pieza: dict, evento: dict | None = None) -> None:
        """Guarda el estado actual de la pieza y, si se da, añade `evento` a su historial (auditoría:
        revisiones del robot, decisiones tuyas o automáticas, publicación). El historial nunca se borra."""
        reg = self.registro()
        previo = next((r for r in reg if r["id"] == pieza["id"]), {})
        nuevo = {k: pieza.get(k, previo.get(k)) for k in self.CAMPOS_REGISTRO}
        nuevo["historial"] = list(previo.get("historial") or []) + ([evento] if evento else [])
        # «aprobada_qc» no se pierde nunca: es el histórico de piezas que pasaron el control de calidad
        nuevo["aprobada_qc"] = bool(nuevo.get("aprobada_qc") or previo.get("aprobada_qc"))
        reg = [r for r in reg if r["id"] != pieza["id"]] + [nuevo]
        escribir_json(self.registro_p, reg)

    # ---------- topes de IA ----------
    # Una «tarea de IA» = un encargo de redacción. Semana = los últimos 7 días naturales INCLUYENDO hoy
    # (hoy-6 .. hoy), una ventana móvil: no depende de en qué día de la semana se ejecute la fábrica.
    def ia_usos(self):
        """Lista de usos, o None si ia_uso.json está corrupto (entonces se asume el tope alcanzado)."""
        try:
            usos = leer_json(self.ia_uso_p, [])
        except (ValueError, OSError):
            return None
        return usos if isinstance(usos, list) else None

    def ia_conteo(self, usos=None) -> dict:
        usos = self.ia_usos() if usos is None else usos
        cfg = self.config.get("ia", {})
        h = dt.date.fromisoformat(hoy())
        desde = h - dt.timedelta(days=6)
        n_hoy = n_sem = 0
        for u in usos or []:
            try:
                f = dt.date.fromisoformat(str(u["fecha"])[:10])
            except (KeyError, ValueError):
                continue
            if f == h:
                n_hoy += 1
            if desde <= f <= h:
                n_sem += 1
        return {"hoy": n_hoy, "tope_dia": cfg.get("tope_dia"), "semana": n_sem, "tope_semana": cfg.get("tope_semana")}

    def ia_permite(self) -> tuple[bool, str]:
        """¿Se puede crear un encargo de redacción nuevo ahora? Devuelve (sí/no, motivo si no)."""
        usos = self.ia_usos()
        if usos is None:
            return False, "ia_uso.json está corrupto: no se puede comprobar el tope de IA"
        c = self.ia_conteo(usos)
        if c["tope_dia"] is not None and c["hoy"] >= c["tope_dia"]:
            return False, f"tope diario de IA alcanzado ({c['hoy']}/{c['tope_dia']} tareas hoy)"
        if c["tope_semana"] is not None and c["semana"] >= c["tope_semana"]:
            return False, f"tope semanal de IA alcanzado ({c['semana']}/{c['tope_semana']} tareas en 7 días)"
        return True, ""

    def ia_registrar(self, pieza_id: str, tipo: str = "redaccion") -> None:
        usos = self.ia_usos() or []
        usos.append({"fecha": hoy(), "pieza": pieza_id, "tipo": tipo})
        escribir_json(self.ia_uso_p, usos)

    def ia_ya_contada(self, pieza_id: str, tipo: str = "redaccion") -> bool:
        return any(u.get("pieza") == pieza_id and u.get("tipo") == tipo for u in (self.ia_usos() or []))

    # ---------- pausa ----------
    def pausado(self) -> bool:
        return self.pausa_p.exists()

    def comprobar_pausa(self, estacion: str) -> None:
        if self.pausado():
            self.log(estacion, "aviso", "Fábrica en pausa: la estación no arranca.")
            raise SystemExit(3)

    # ---------- estado para el panel ----------
    def _estado(self) -> dict:
        est = leer_json(self.estado_p, None)
        if not est:
            est = {"version": 1, "pausado": False, "lote": None, "demo": False,
                   "estaciones": [{"id": i, "nombre": n, "estado": "inactiva", "procesadas": 0, "ultima": None} for i, n in ESTACIONES],
                   "piezas": [], "contadores": {"aprobadas": 0, "rechazadas": 0, "pendientes": 0, "empaquetadas": 0},
                   "registro": [], "avisos_fijos": []}
        est.setdefault("avisos_fijos", [])
        return est

    def _guardar_estado(self, est: dict) -> None:
        """Escribe estado.json y estado.js (atómico). Siempre los dos a la vez."""
        import estado_panel  # import tardío: estado_panel usa este módulo
        est["actualizado"] = ahora()
        est["pausado"] = self.pausa_p.exists()
        estado_panel.completar(self, est)
        escribir_json(self.estado_p, est)
        escribir_texto(self.estado_js_p, "window.ESTADO_FABRICA = " + js_seguro(est) + ";\n")

    def aviso(self, tipo: str, texto: str) -> None:
        """Aviso persistente para el panel (tipo: pausa_tope | error | sin_fuente | info). Sin duplicados del mismo día."""
        est = self._estado()
        fijos = est["avisos_fijos"]
        if not any(a["tipo"] == tipo and a["texto"] == texto and a["fecha"][:10] == hoy() for a in fijos):
            fijos.append({"tipo": tipo, "texto": texto, "fecha": ahora()})
        est["avisos_fijos"] = fijos[-MAX_AVISOS:]
        self._guardar_estado(est)

    def refrescar_estado(self) -> None:
        """Recalcula y reescribe estado.json/estado.js sin ejecutar ninguna estación."""
        self.sincronizar_estado()

    def estacion(self, eid: str, estado: str, procesadas: int | None = None) -> None:
        est = self._estado()
        for e in est["estaciones"]:
            if e["id"] == eid:
                e["estado"] = estado
                e["ultima"] = ahora()
                if procesadas is not None:
                    e["procesadas"] = procesadas
        est["lote"] = self.lote_actual()
        self._guardar_estado(est)

    def log(self, eid: str, nivel: str, mensaje: str) -> None:
        print(f"[{eid}] {nivel.upper():5} {mensaje}")
        est = self._estado()
        t = ahora()
        est["registro"].append({"t": t, "fecha": t, "estacion": eid, "nivel": nivel, "mensaje": mensaje})
        est["registro"] = est["registro"][-MAX_REGISTRO:]
        self._guardar_estado(est)

    def piezas_visibles(self) -> list[dict]:
        """Piezas del lote actual + las de lotes anteriores que siguen esperando tu OK (estado «aprobada»)."""
        actual = self.lote_actual()
        out = []
        for lote in self.lotes():
            for p in leer_json(self.trabajo / lote / "piezas.json", []):
                if lote == actual or p.get("estado") == "aprobada":
                    out.append(p)
        return out

    def sincronizar_estado(self, piezas=None) -> None:
        """`piezas` se admite por compatibilidad: el estado siempre se recalcula leyendo los lotes en disco."""
        est = self._estado()
        piezas = self.piezas_visibles()
        reg = self.registro()
        est["contadores"] = {
            "aprobadas": sum(1 for r in reg if r["estado"] in ("aprobada", "empaquetada")),
            "empaquetadas": sum(1 for r in reg if r["estado"] == "empaquetada"),
            "rechazadas": sum(1 for r in reg if r["estado"] == "rechazada"),
            "devueltas": sum(1 for r in reg if r["estado"] == "devuelta"),
            "esperando_ok": sum(1 for p in piezas if p["estado"] == "aprobada"),
            "pendientes": sum(1 for p in piezas if p["estado"] in ("en_proceso", "esperando_redaccion")),
        }
        est["lote"] = self.lote_actual()
        self._guardar_estado(est)


def rechazar(pieza: dict, estacion: str, motivo: str) -> None:
    pieza["estado"] = "rechazada"
    pieza["estacion"] = estacion
    pieza["motivo"] = motivo


def activas(piezas) -> list[dict]:
    return [p for p in piezas if p["estado"] == "en_proceso"]


def arrancar(eid: str, argv=None):
    """Cabecera común de cada estación: espacio, pausa y estado 'trabajando'."""
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--espacio", help="directorio de trabajo (por defecto fabrica/)")
    ap.add_argument("--lote")
    ap.add_argument("--demanda")
    ap.add_argument("--descargar", action="store_true")
    a = ap.parse_args(argv)
    esp = Espacio(Path(a.espacio) if a.espacio else None)
    esp.comprobar_pausa(eid)
    esp.estacion(eid, "trabajando")
    return esp, a


# ---------- números en español (para el control de cifras del texto) ----------
RX_NUM = re.compile(r"(?<![\w.,])[-+−]?\d{1,3}(?:\.\d{3})+(?:,\d+)?(?![\d])|(?<![\w.,])[-+−]?\d+(?:,\d+)?(?![\d])")


def numeros_en_texto(texto: str) -> list[tuple[str, float, int]]:
    """Devuelve (literal, valor, decimales) de cada número escrito en formato español."""
    out = []
    for m in RX_NUM.finditer(texto):
        lit = m.group(0).replace("−", "-")
        limpio = lit.replace(".", "").replace(",", ".")
        dec = len(limpio.split(".")[1]) if "." in limpio else 0
        out.append((m.group(0), float(limpio), dec))
    return out


def fmt_num(x: float, dec: int = 0) -> str:
    s = f"{x:,.{dec}f}".replace(",", "§").replace(".", ",").replace("§", ".")
    # Norma española: sin separador de millar en números de 4 cifras
    entero = s.split(",")[0].lstrip("-")
    if len(entero) == 5 and entero[1] == ".":
        s = s.replace(".", "", 1)
    return s


def normaliza(s: str) -> str:
    from comun import sin_acentos
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]", " ", sin_acentos(s).lower())).strip()
