"""Percentil y puntuación z de peso y talla de un niño de 0 a 5 años con los Patrones de Crecimiento Infantil de la OMS (método LMS).

Fuente: OMS, «WHO Child Growth Standards: Length/height-for-age, weight-for-age, weight-for-length, weight-for-height and body mass
index-for-age. Methods and development» (2006), capítulo «Computation of centiles and z-scores», pp. 301-303
(https://www.who.int/publications/i/item/924154693X). Tablas L, M, S por sexo y mes de edad: data/who_crecimiento_lms.json
(descarga con scripts/descargar_who_crecimiento.py desde www.who.int / cdn.who.int).

    z = ((y / M)^L − 1) / (L · S)            si L ≠ 0   (talla: L = 1, z = (y − M) / (M · S))
    z = ln(y / M) / S                        si L = 0
    Peso: si z > 3  →  z* = 3 + (y − SD3pos) / (SD3pos − SD2pos);  si z < −3  →  z* = −3 + (y − SD3neg) / (SD2neg − SD3neg)
          con SDk = M · (1 + L · S · k)^(1/L)
    percentil = 100 · Φ(z)    (Φ = función de distribución de la normal estándar)

Edad en meses cumplidos (0 a 60). Hasta 23 meses la talla se compara con la longitud (tumbado) y desde 24 con la estatura (de pie).
La misma lógica está en fabrica/calculadoras/percentil_peso_talla_bebe/puro.js (variable global DATOS).
"""
import json
import math
from functools import lru_cache
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "who_crecimiento_lms.json"
LB_KG, IN_CM = 0.45359237, 2.54


@lru_cache(maxsize=1)
def _tablas():
    d = json.loads(DATA.read_text(encoding="utf-8"))
    t = {"peso": {}, "talla": {}}
    for s in d["series"]:
        if s["indicador"] not in t:  # las series de IMC son de imc_infantil_percentil
            continue
        t[s["indicador"]].setdefault(s["sexo"], []).extend((o["L"], o["M"], o["S"]) for o in s["filas"])
    return t


def _num(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo) from None
    if v != v or v in (math.inf, -math.inf):
        raise ValueError(campo)
    return v


def _cut(L, M, S, k):
    return M * (1 + L * S * k) ** (1 / L) if L else M * math.exp(S * k)


def _z(y, L, M, S, restringido):
    z = math.log(y / M) / S if L == 0 else ((y / M) ** L - 1) / (L * S)
    if restringido:
        if z > 3:
            s3, s2 = _cut(L, M, S, 3), _cut(L, M, S, 2)
            return 3 + (y - s3) / (s3 - s2)
        if z < -3:
            s3, s2 = _cut(L, M, S, -3), _cut(L, M, S, -2)
            return -3 + (y - s3) / (s2 - s3)
    return z


def _pct(z):
    return 100 * 0.5 * (1 + math.erf(z / math.sqrt(2)))


def detalle(**e):
    sexo = e.get("sexo")
    if sexo not in ("nino", "nina"):
        raise ValueError("sexo")
    m = _num(e.get("meses"), "meses")
    if not (0 <= m <= 60 and m == int(m)):
        raise ValueError("meses")
    m = int(m)
    peso, talla = _num(e.get("peso"), "peso"), _num(e.get("talla"), "talla")
    if e.get("unidades") == "imperial":
        peso, talla = peso * LB_KG, talla * IN_CM
    if not (1 <= peso <= 30):
        raise ValueError("peso")
    if not (35 <= talla <= 125):
        raise ValueError("talla")
    t = _tablas()
    Lp, Mp, Sp = t["peso"][sexo][m]
    Lt, Mt, St = t["talla"][sexo][m]
    zp, zt = _z(peso, Lp, Mp, Sp, True), _z(talla, Lt, Mt, St, False)
    return {"percentil_peso": _pct(zp), "z_peso": zp, "mediana_peso": Mp, "percentil_talla": _pct(zt), "z_talla": zt,
            "mediana_talla": Mt, "peso_kg": peso, "talla_cm": talla}


def calcular(**e):
    return detalle(**e)["percentil_peso"]
