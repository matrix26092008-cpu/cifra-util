"""Utilidades comunes de la fábrica: rutas, configuración, estado (para el panel), registro, pausa.

Diseño:
- Cada estación es un script independiente que lee lo que dejó la anterior en trabajo/<lote>/
  y escribe su resultado. Ninguna estación hace bucles indefinidos ni llamadas de red.
- fabrica/estado.json  -> lo que ve el panel (Fase 3): estaciones, piezas, contadores, registro.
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
CATEGORIAS = ("vivienda", "pensiones", "impuestos")
MAX_REGISTRO = 300


def ahora() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def hoy() -> str:
    return os.environ.get("FABRICA_HOY") or dt.date.today().isoformat()


def leer_json(p: Path, defecto=None):
    if not p.exists():
        return defecto
    with open(p, encoding="utf-8") as f:
        return json.load(f)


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
        self.paquetes = self.base / "paquetes"
        self.estado_p = self.base / "estado.json"
        self.registro_p = self.base / "registro.json"
        self.pausa_p = self.base / "PAUSA"
        self.config = leer_json(FABRICA / "config.json")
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

    # ---------- registro histórico ----------
    def registro(self) -> list[dict]:
        return leer_json(self.registro_p, [])

    def anotar_registro(self, pieza: dict) -> None:
        reg = [r for r in self.registro() if r["id"] != pieza["id"]]
        reg.append({k: pieza.get(k) for k in ("id", "tema", "slug", "categoria", "titulo", "estado", "motivo", "lote", "fecha")})
        escribir_json(self.registro_p, reg)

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
                   "registro": []}
        return est

    def _guardar_estado(self, est: dict) -> None:
        est["actualizado"] = ahora()
        est["pausado"] = self.pausa_p.exists()
        escribir_json(self.estado_p, est)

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
        est["registro"].append({"t": ahora(), "estacion": eid, "nivel": nivel, "mensaje": mensaje})
        est["registro"] = est["registro"][-MAX_REGISTRO:]
        self._guardar_estado(est)

    def sincronizar_estado(self, piezas) -> None:
        est = self._estado()
        est["piezas"] = [{k: p.get(k) for k in ("id", "slug", "titulo", "categoria", "estacion", "estado", "motivo")} for p in piezas]
        reg = self.registro()
        est["contadores"] = {
            "aprobadas": sum(1 for r in reg if r["estado"] in ("aprobada", "empaquetada")),
            "empaquetadas": sum(1 for r in reg if r["estado"] == "empaquetada"),
            "rechazadas": sum(1 for r in reg if r["estado"] == "rechazada"),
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
