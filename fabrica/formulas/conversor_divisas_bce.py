"""Conversión entre dos divisas con los tipos de cambio de referencia del euro del Banco Central Europeo (BCE).

Fuente: BCE, «euro foreign exchange reference rates» (fichero eurofxref-hist), en data/bce_tipos_cambio.json (descargado con
scripts/descargar_bce_tipos_cambio.py). Cada tipo es cuántas unidades de la divisa equivalen a 1 EUR (el euro vale 1). Cruce vía el euro:
    importe en EUR = importe / tipo(de)        resultado = importe en EUR · tipo(a) = importe · tipo(a) / tipo(de)
`fecha` (AAAA-MM-DD) es un día con tipos publicados (día laborable); si falta, se usa la última fecha del fichero.
Son tipos de referencia solo con fines informativos: no son los que aplica un banco o una casa de cambio.
"""
import json
import re
from functools import lru_cache
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data"
_RX = re.compile(r"^\d{4}-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])$")


@lru_cache(maxsize=1)
def _tipos():
    d = json.loads((DATA / "bce_tipos_cambio.json").read_text(encoding="utf-8"))
    return d["monedas"], {o["periodo"]: o for o in d["series"][0]["observaciones"]}


def _tipo(o, divisa):
    return 1.0 if divisa == "EUR" else o[divisa]


def detalle(importe, de, a, fecha=None):
    monedas, por_fecha = _tipos()
    if not (isinstance(importe, (int, float)) and not isinstance(importe, bool) and 0 < importe <= 1e12):
        raise ValueError("importe")
    validas = set(monedas) | {"EUR"}
    if de not in validas:
        raise ValueError("de")
    if a not in validas:
        raise ValueError("a")
    if fecha is None or fecha == "":
        fecha = max(por_fecha)
    if not (isinstance(fecha, str) and _RX.match(fecha)) or fecha not in por_fecha:
        raise ValueError("fecha")
    o = por_fecha[fecha]
    t_de, t_a = _tipo(o, de), _tipo(o, a)
    en_eur = importe / t_de
    return {"resultado": en_eur * t_a, "importe_eur": en_eur, "tipo": t_a / t_de, "tipo_inverso": t_de / t_a,
            "tipo_de": t_de, "tipo_a": t_a, "fecha": fecha}


def calcular(importe, de, a, fecha=None):
    """Importe convertido, en la divisa de destino."""
    return detalle(importe, de, a, fecha)["resultado"]
