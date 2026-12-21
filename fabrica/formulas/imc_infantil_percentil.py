"""Percentil y puntuación z del IMC para la edad de un niño o adolescente de 0 a 19 años (OMS, método LMS).

Fuentes (OMS): de 0 a 5 años, los Patrones de Crecimiento Infantil (WHO Child Growth Standards, 2006), tablas de «body mass index-for-age»
(https://www.who.int/toolkits/child-growth-standards/standards/body-mass-index-for-age-bmi-for-age); de 5 a 19 años, la Referencia de
Crecimiento OMS 2007 (https://www.who.int/tools/growth-reference-data-for-5to19-years/indicators/bmi-for-age) y su documento
«Computation of centiles and z-scores for height-for-age, weight-for-age and BMI-for-age». Tablas L, M, S por sexo y mes de edad
(0 a 228 meses): data/who_crecimiento_lms.json (series «imc»; descarga con scripts/descargar_who_crecimiento.py).

    IMC = peso (kg) / talla (m)²
    z = ((IMC / M)^L − 1) / (L · S)          si L ≠ 0
    z = ln(IMC / M) / S                      si L = 0
    si z > 3  →  z* = 3 + (IMC − SD3pos) / (SD3pos − SD2pos);  si z < −3  →  z* = −3 + (IMC − SD3neg) / (SD2neg − SD3neg)
          con SDk = M · (1 + L · S · k)^(1/L)
    percentil = 100 · Φ(z)    (Φ = función de distribución de la normal estándar)

Edad en meses cumplidos (0 a 228). Hasta 23 meses la talla es la longitud (tumbado) y desde 24 la estatura (de pie); de 0 a 60 meses
se usan los Patrones 2006 y de 61 a 228 la Referencia 2007. La misma lógica está en fabrica/calculadoras/imc_infantil_percentil/puro.js
(variable global DATOS).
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
    t = {}
    for s in d["series"]:
        if s["indicador"] == "imc":
            t.setdefault(s["sexo"], []).extend((o["L"], o["M"], o["S"]) for o in s["filas"])
    for v in t.values():
        assert len(v) == 229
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


def _z(y, L, M, S):
    z = math.log(y / M) / S if L == 0 else ((y / M) ** L - 1) / (L * S)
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
    if not (0 <= m <= 228 and m == int(m)):
        raise ValueError("meses")
    m = int(m)
    peso, talla = _num(e.get("peso"), "peso"), _num(e.get("talla"), "talla")
    if e.get("unidades") == "imperial":
        peso, talla = peso * LB_KG, talla * IN_CM
    if not (1 <= peso <= 200):
        raise ValueError("peso")
    if not (35 <= talla <= 220):
        raise ValueError("talla")
    imc = peso / (talla / 100) ** 2
    L, M, S = _tablas()[sexo][m]
    z = _z(imc, L, M, S)
    return {"percentil": _pct(z), "z": z, "imc": imc, "mediana": M, "peso_kg": peso, "talla_cm": talla}


def calcular(**e):
    return detalle(**e)["percentil"]
