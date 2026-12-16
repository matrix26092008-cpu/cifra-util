"""Nueva cuota de una hipoteca a tipo variable al revisarla con el Euríbor a 12 meses oficial del Banco de España.

Fuente: Banco de España, Portal del Cliente Bancario, «Calcula la nueva cuota de tu hipoteca» (28/06/2022): el nuevo tipo es
«el valor del nuevo euríbor más el diferencial contratado» y la cuota se calcula con el capital pendiente, ese tipo y el plazo que
queda hasta el final de la hipoteca. https://clientebancario.bde.es/pcb/es/blog/calcula-la-nueva-cuota-de-tu-hipoteca.html
El Euríbor sale de data/euribor_12m_bde.json (serie D_1NBAF472 del Boletín Estadístico del Banco de España; descarga con
scripts/descargar_euribor_bde.py). Cuota por el sistema de amortización francés (misma hipótesis que hipoteca_cuota_francesa):

    tipo = euríbor + diferencial      i = tipo / 100 / 12      n = años restantes · 12
    cuota = C · i / (1 − (1 + i)^−n)      (si i = 0, cuota = C / n)

La misma lógica está en fabrica/calculadoras/euribor_revision_hipoteca/puro.js (variable global DATOS = {primero, ultimo, v}).
"""
import json
import re
from functools import lru_cache
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data"
_RX = re.compile(r"^(\d{4})-(0[1-9]|1[0-2])$")


@lru_cache(maxsize=1)
def _euribor():
    d = json.loads((DATA / "euribor_12m_bde.json").read_text(encoding="utf-8"))
    return {o["periodo"]: o["valor"] for o in d["series"][0]["observaciones"]}


def _num(x, campo):
    if isinstance(x, bool) or not isinstance(x, (int, float)) or x != x:
        raise ValueError(campo)
    return x


def _cuota(capital, tipo, n):
    i = tipo / 100 / 12
    if abs(i) < 1e-12:
        return capital / n
    return capital * i / (1 - (1 + i) ** -n)


def detalle(capital_pendiente, anios_restantes, diferencial, mes_referencia, cuota_actual=None):
    c = _num(capital_pendiente, "capital_pendiente")
    a = _num(anios_restantes, "anios_restantes")
    d = _num(diferencial, "diferencial")
    if not (0 < c <= 1e8):
        raise ValueError("capital_pendiente")
    if not (1 / 12 <= a <= 50):
        raise ValueError("anios_restantes")
    if not (-5 <= d <= 15):
        raise ValueError("diferencial")
    if not (isinstance(mes_referencia, str) and _RX.match(mes_referencia) and mes_referencia in _euribor()):
        raise ValueError("mes_referencia")
    if cuota_actual is not None:
        if _num(cuota_actual, "cuota_actual") < 0 or cuota_actual > 1e7:
            raise ValueError("cuota_actual")
    eur = _euribor()[mes_referencia]
    tipo = eur + d
    if not tipo > -100:
        raise ValueError("diferencial")
    n = max(1, int(a * 12 + 0.5))
    cuota = _cuota(c, tipo, n)
    r = {"euribor": eur, "tipo": tipo, "meses": n, "nueva_cuota": cuota, "total_a_pagar": cuota * n,
         "intereses_totales": cuota * n - c,
         "cuota_euribor_menos_1": _cuota(c, tipo - 1, n) if tipo - 1 > -100 else None,
         "cuota_euribor_mas_1": _cuota(c, tipo + 1, n)}
    if cuota_actual:
        r["cuota_actual"] = cuota_actual
        r["diferencia_mensual"] = cuota - cuota_actual
        r["diferencia_anual"] = (cuota - cuota_actual) * 12
    return r


def calcular(capital_pendiente, anios_restantes, diferencial, mes_referencia, cuota_actual=None):
    """Nueva cuota mensual (€)."""
    return detalle(capital_pendiente, anios_restantes, diferencial, mes_referencia, cuota_actual)["nueva_cuota"]
