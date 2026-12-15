"""IRPF ejercicio 2025 (Renta 2025): cuota íntegra estatal y autonómica (régimen común).

Fuente de la fórmula: Ley 35/2006 del IRPF, texto consolidado del BOE (BOE-A-2006-20764):
  art. 19.2 (gastos deducibles del trabajo), art. 20 (reducción por rendimientos del trabajo),
  art. 56 (reparto del mínimo personal y familiar entre base general y del ahorro), arts. 57-61 (mínimos),
  art. 63 (escala estatal y su minoración por el mínimo), art. 66 y 76 (base del ahorro), art. 74 (escala autonómica).
Cifras (escalas y mínimos autonómicos 2025): data/impuestos_irpf_escala.json, transcritas del Manual práctico de
Renta 2025 de la AEAT (caps. 14 y 15) y comprobadas tramo a tramo.

No incluye: deducciones (estatales ni autonómicas), anualidades por alimentos, rentas exentas con progresividad,
mínimos por ascendientes y discapacidad, ni País Vasco/Navarra (régimen foral). Da la CUOTA ÍNTEGRA, no lo que
sale a pagar o devolver.

calcular(**entrada) devuelve un número (lo usa el control de calidad con los casos de prueba):
  operacion="escala", ambito="estatal"|<ccaa>|"ahorro", base=… → cuota de aplicar la escala a «base»
  operacion="cuota_integra", parte="estatal"|"autonomica", ccaa=…, base_general=…, base_ahorro=…,
           minimo_estatal=…, minimo_autonomico=…  (si no se dan los mínimos, se calculan con edad/hijos)
  operacion="minimo", parte=…, ccaa=…, edad=…, hijos=…, menores3=…, hijos_compartidos=bool
  operacion="base_trabajo", bruto=…, cotizaciones=…  → base liquidable general si solo hay rendimientos del trabajo
"""
from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path

DATOS = Path(__file__).resolve().parents[2] / "data" / "impuestos_irpf_escala.json"


@lru_cache(maxsize=1)
def datos() -> dict:
    return json.loads(DATOS.read_text(encoding="utf-8"))


def _tramos(ambito: str) -> list[dict]:
    d = datos()
    if ambito == "estatal":
        return d["escala_general"]["estatal"]["tramos"]
    if ambito == "ahorro":
        return d["escala_ahorro"]["estatal"]  # la autonómica del ahorro es idéntica (art. 76)
    return d["escala_general"]["autonomicas"][ambito]["tramos"]


def escala(ambito: str, base: float) -> float:
    """Cuota de aplicar una escala a una base (tabla: base hasta, cuota, tipo del resto)."""
    if base <= 0:
        return 0.0
    t = [x for x in _tramos(ambito) if x["desde"] <= base][-1]
    return round(t["cuota"] + (base - t["desde"]) * t["tipo"] / 100, 2)


def minimo(parte: str, ccaa: str, edad: int = 30, hijos: int = 0, menores3: int = 0, hijos_compartidos: bool = False) -> float:
    """Mínimo personal y familiar (contribuyente + descendientes). Arts. 57, 58 y 61.1.ª Ley IRPF y, para la parte
    autonómica, los importes propios de la comunidad (Manual práctico Renta 2025, cap. 14)."""
    d = datos()["minimos"]
    m = d["estatal"] if parte == "estatal" else d["autonomicos"][ccaa]
    total = m["contribuyente"]
    if edad > 65:
        total = m.get("contribuyente_si_mas65", m["contribuyente"]) + m["mas65"]
        if edad > 75:
            total += m["mas75"]
    desc = [m["desc"]["1"], m["desc"]["2"], m["desc"]["3"], m["desc"]["4_y_siguientes"]]
    fam = sum(desc[min(i, 3)] for i in range(max(0, int(hijos))))
    fam += m["menor3"] * max(0, min(int(menores3), int(hijos)))
    if hijos_compartidos:  # art. 61.1.ª: se prorratea a partes iguales entre quienes tienen derecho
        fam /= 2
    return round(total + fam, 2)


def base_trabajo(bruto: float, cotizaciones: float) -> float:
    """Base liquidable general cuando SOLO hay rendimientos del trabajo y no hay otras reducciones (planes de
    pensiones, etc.). Art. 19.2 a) y f) y art. 20 Ley IRPF (redacción vigente desde 2024)."""
    r = datos()["rendimientos_trabajo"]
    a20 = r["reduccion_art20"]
    neto_previo = max(0.0, bruto - cotizaciones)  # art. 20: rendimiento neto = íntegro − gastos a) a e) del 19.2
    otros = min(r["otros_gastos_art19_2f"], neto_previo)  # 19.2 f): 2.000 €, con el límite del rendimiento
    if neto_previo <= a20["tramo1_hasta"]:
        red = a20["tramo1_reduccion"]
    elif neto_previo <= a20["tramo2_hasta"]:
        red = a20["tramo1_reduccion"] - a20["tramo2_coef"] * (neto_previo - a20["tramo1_hasta"])
    elif neto_previo < a20["umbral_max"]:
        red = a20["tramo3_base"] - a20["tramo3_coef"] * (neto_previo - a20["tramo2_hasta"])
    else:
        red = 0.0
    return round(max(0.0, neto_previo - otros - max(0.0, red)), 2)


def cuota_integra(parte: str, ccaa: str, base_general: float, base_ahorro: float = 0.0,
                  minimo_estatal: float | None = None, minimo_autonomico: float | None = None, **familia) -> float:
    """Art. 56.2 (reparto del mínimo), 63.1.2.º y 66/76: cuota = escala(base) − escala(parte de la base que es mínimo)."""
    amb = "estatal" if parte == "estatal" else ccaa
    mpf = minimo_estatal if parte == "estatal" else minimo_autonomico
    if mpf is None:
        mpf = minimo(parte, ccaa, **familia)
    bg, ba = max(0.0, base_general), max(0.0, base_ahorro)
    min_g = min(mpf, bg)
    min_a = min(max(0.0, mpf - bg), ba)
    general = max(0.0, escala(amb, bg) - escala(amb, min_g))
    ahorro = max(0.0, escala("ahorro", ba) - escala("ahorro", min_a))
    return round(general + ahorro, 2)


def calcular(operacion: str, **e) -> float:
    if operacion == "escala":
        return escala(e["ambito"], e["base"])
    if operacion == "minimo":
        return minimo(**e)
    if operacion == "base_trabajo":
        return base_trabajo(e["bruto"], e["cotizaciones"])
    if operacion == "cuota_integra":
        return cuota_integra(**e)
    raise ValueError(f"operación desconocida: {operacion}")
