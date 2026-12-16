"""Pensión de jubilación ordinaria (Régimen General): edad ordinaria, porcentaje por años cotizados y pensión bruta
estimada = base reguladora × porcentaje, con el límite máximo de las pensiones causadas en 2026.

La base reguladora NO se calcula aquí: la introduce el usuario (art. 209 LGSS; la da la Seguridad Social).

Fuentes (texto consolidado BOE-A-2015-11724, «Última actualización publicada el 25/11/2026»,
https://www.boe.es/buscar/act.php?id=BOE-A-2015-11724):
  - art. 210.1: «a) Por los primeros quince años cotizados, el 50 por ciento. b) A partir del año decimosexto, por cada
    mes adicional de cotización, comprendido entre los meses uno y doscientos cuarenta y ocho, se añadirá el 0,19 por
    ciento, y por cada uno de los que rebasen el mes doscientos cuarenta y ocho, se añadirá el 0,18 por ciento, sin que
    el porcentaje aplicable a la base reguladora supere el 100 por cien […]».
  - disposición transitoria novena (porcentajes del art. 210.1.b por años): 2013-2019 meses 1-163 al 0,21 y 83
    siguientes al 0,19; 2020-2022 1-106 al 0,21 y 146 al 0,19; 2023-2026 1-49 al 0,21 y 209 al 0,19; a partir de 2027
    1-248 al 0,19 y 16 al 0,18.
  - art. 205.1 y DT 7.ª: edad ordinaria y mínimo de 15 años cotizados (ver edad_jubilacion.py).
  - art. 57: el importe inicial no puede superar la cuantía íntegra mensual fijada cada año.
Límite 2026: Real Decreto-ley 3/2026, art. 1 (BOE-A-2026-2548, convalidado: Resolución BOE-A-2026-4668) y Real Decreto
241/2026, art. 3 (BOE-A-2026-6977): 3.359,60 euros mensuales (47.034,40 anuales, 14 pagas).
Seguridad Social (Jubilación ordinaria > Cuantía) repite los porcentajes de 2026 y de 2027 en adelante.

Supuestos: jubilación justo a la edad ordinaria (sin complemento por demora del art. 210.2 ni coeficientes reductores
de la jubilación anticipada), Régimen General, sin complemento a mínimos ni complemento de brecha de género.
El límite aplicado es el de las pensiones causadas en 2026; para años posteriores lo fijará la norma de cada año.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("edad_jubilacion", Path(__file__).with_name("edad_jubilacion.py"))
_edad = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_edad)

PENSION_MAXIMA_2026 = 3359.60  # euros/mes, 14 pagas (RDL 3/2026 art. 1; RD 241/2026 art. 3.1)
PAGAS = 14

# DT 9.ª LGSS: (primer año, último año) -> [(meses del tramo, porcentaje por mes en centésimas)]
TRAMOS_DT9 = [
    ((2013, 2019), [(163, 21), (83, 19)]),
    ((2020, 2022), [(106, 21), (146, 19)]),
    ((2023, 2026), [(49, 21), (209, 19)]),
    ((2027, 9999), [(248, 19), (16, 18)]),  # = art. 210.1.b
]


def porcentaje(meses_cotizados, anio):
    """Porcentaje sobre la base reguladora (art. 210.1 y DT 9.ª) para el año del hecho causante."""
    if meses_cotizados < 180:
        return 0.0
    extra = meses_cotizados - 180
    tramos = next(t for (a, b), t in TRAMOS_DT9 if a <= anio <= b)
    cent = 5000  # 50,00 % en centésimas de punto
    for n, p in tramos:
        usados = min(extra, n)
        cent += usados * p
        extra -= usados
    return min(cent, 10000) / 100


def _base(v):
    try:
        f = float(v)
    except (TypeError, ValueError):
        raise ValueError("base_reguladora") from None
    if f != f or not 0 < f <= 100000:
        raise ValueError("base_reguladora")
    return f


def detalle(fecha_nacimiento, anios_cotizados, meses_cotizados=0, base_reguladora=None):
    br = _base(base_reguladora)
    ed = _edad.detalle(fecha_nacimiento, anios_cotizados, meses_cotizados)
    cot = ed["meses_cotizados_total"]
    anio = ed["anio_jubilacion"]
    pct = porcentaje(cot, anio)
    sin_tope = round(br * pct / 100, 2)
    con_tope = min(sin_tope, PENSION_MAXIMA_2026)
    tramo = next(f"{a}-{b}" if b < 9999 else f"{a} en adelante" for (a, b), _ in TRAMOS_DT9 if a <= anio <= b)
    meses_100 = 180 + sum(n for (a, b), t in TRAMOS_DT9 if a <= anio <= b for n, _ in t)
    return {
        **ed,
        "porcentaje": pct,
        "tramo_porcentajes": tramo,
        "meses_para_100": meses_100,
        "sin_derecho": cot < 180,
        "pension_sin_tope": sin_tope,
        "pension_maxima": PENSION_MAXIMA_2026,
        "tope_aplicado": sin_tope > PENSION_MAXIMA_2026,
        "pension_mensual": round(con_tope, 2),
        "pension_anual": round(con_tope * PAGAS, 2),
        "base_reguladora": br,
    }


def calcular(fecha_nacimiento, anios_cotizados, meses_cotizados=0, base_reguladora=None):
    """Pensión bruta mensual estimada (14 pagas), ya limitada a la pensión máxima de 2026."""
    return detalle(fecha_nacimiento, anios_cotizados, meses_cotizados, base_reguladora)["pension_mensual"]
