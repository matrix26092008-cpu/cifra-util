"""Hipoteca a tipo fijo frente a tipo variable: cuota de cada una con las mismas condiciones (capital y plazo).

Fuente (España): Banco de España, Portal del Cliente Bancario, «Hipoteca a tipo fijo o variable»: en el tipo fijo «el tipo de
interés y, por lo tanto, la cuota mensual a pagar permanecen fijos durante toda la vida del préstamo»; en el variable el tipo
«se revisará normalmente de forma anual o semestral» según el índice. El tipo variable es «el nuevo euríbor más el diferencial
contratado» (Portal del Cliente Bancario, «Calcula la nueva cuota de tu hipoteca»). La cuota sale del sistema francés del
Simulador de préstamo hipotecario del Banco de España (cuotas iguales, pagos mensuales), que ya implementa
hipoteca_cuota_francesa.py (se reutiliza, no se duplica).

    tipo_variable = euríbor + diferencial        cuota = C · i / (1 − (1 + i)^−n)       i = tipo / 100 / 12, n = años · 12
    euríbor de equilibrio = tipo_fijo − diferencial  (con el mismo capital y plazo, las dos cuotas son iguales si y solo si
    los dos tipos son iguales)

Hipótesis: el euríbor que se escribe se mantiene todo el plazo (no es una previsión). La misma lógica está en
fabrica/calculadoras/hipoteca_fija_vs_variable/puro.js.
"""
import importlib.util
from pathlib import Path

_ruta = Path(__file__).with_name("hipoteca_cuota_francesa.py")
_spec = importlib.util.spec_from_file_location("hipoteca_cuota_francesa_reutilizada", _ruta)
_hip = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_hip)

DESPLAZAMIENTOS = (-1, 0, 1, 2)


def _num(x, campo):
    if isinstance(x, bool) or not isinstance(x, (int, float)) or x != x:
        raise ValueError(campo)
    return x


def _cuota(capital, anios, tipo):
    return _hip.calcular(precio=capital, ahorro=0, anios=anios, tin=tipo)


def detalle(capital, anios, tipo_fijo, euribor, diferencial):
    c = _num(capital, "capital")
    a = _num(anios, "anios")
    tf = _num(tipo_fijo, "tipo_fijo")
    eur = _num(euribor, "euribor")
    dif = _num(diferencial, "diferencial")
    if not (0 < c <= 1e8):
        raise ValueError("capital")
    if not (1 <= a <= 50):
        raise ValueError("anios")
    if not (0 <= tf <= 30):
        raise ValueError("tipo_fijo")
    if not (-2 <= eur <= 15):
        raise ValueError("euribor")
    if not (-5 <= dif <= 15):
        raise ValueError("diferencial")
    tv = eur + dif
    if tv < 0:
        raise ValueError("euribor")
    n = round(a * 12)
    cf = _cuota(c, a, tf)
    cv = _cuota(c, a, tv)
    escenarios = []
    for d in DESPLAZAMIENTOS:
        t = tv + d
        escenarios.append({"desplazamiento": d, "tipo": t, "cuota": _cuota(c, a, t) if t >= 0 else None})
    return {"cuota_fija": cf, "cuota_variable": cv, "tipo_variable": tv, "meses": n,
            "diferencia_mensual": cv - cf, "diferencia_total": (cv - cf) * n,
            "total_fija": cf * n, "total_variable": cv * n,
            "intereses_fija": cf * n - c, "intereses_variable": cv * n - c,
            "euribor_equilibrio": tf - dif, "escenarios": escenarios}


def calcular(capital, anios, tipo_fijo, euribor, diferencial):
    """Cuota mensual a tipo variable (euríbor + diferencial) con el euríbor indicado."""
    return detalle(capital, anios, tipo_fijo, euribor, diferencial)["cuota_variable"]
