"""Fecha límite de la próxima ITV (inspección técnica periódica) según el tipo de vehículo y su antigüedad.

Fuente: Real Decreto 920/2017 (inspección técnica de vehículos), BOE-A-2017-12841, texto consolidado (actualización 18/09/2024),
artículo 6.1 (tabla de frecuencia por categoría y antigüedad contada desde la primera matriculación), artículo 6.1 (frecuencias de
taxis, ambulancias, transporte escolar y autoescuelas) y artículo 6.5 (plazo de validez = fecha de la ITV favorable + frecuencia;
si esa fecha cae en los 30 días naturales anteriores al vencimiento de la ITV anterior, la frecuencia se suma a ese vencimiento).

Frecuencias por antigüedad en años cumplidos (a):
  turismo M1:  a < 4 exento; 4 <= a < 10 bienal; a >= 10 anual
  furgoneta N1 (<= 3,5 t): a < 2 exento; 2 <= a < 6 bienal; 6 <= a < 10 anual; a >= 10 semestral
  ciclomotor L1e: a < 3 exento; a >= 3 bienal.   resto L (moto): a < 4 exento; a >= 4 bienal
  caravana O2: a < 6 exento; a >= 6 bienal
  M1 taxi, ambulancia, transporte escolar y de menores: a < 5 anual; a >= 5 semestral
  M1 autoescuela: a < 2 exento; 2 <= a < 5 anual; a >= 5 semestral
Criterio de este cálculo (la tabla dice «hasta X años» y «de más de X años»): la antigüedad en la fecha de base se cuenta en años
cumplidos, de modo que el día en que el vehículo cumple X años ya se aplica la frecuencia siguiente. La primera ITV vence cuando el
vehículo cumple los años de exención. Sumar meses a una fecha que no existe en el mes de destino (29 de febrero, 31) da el último
día de ese mes.
"""
import datetime as dt

TIPOS = {
    "turismo": [(0, None), (4, 24), (10, 12)],
    "furgoneta": [(0, None), (2, 24), (6, 12), (10, 6)],
    "ciclomotor": [(0, None), (3, 24)],
    "moto": [(0, None), (4, 24)],
    "caravana": [(0, None), (6, 24)],
    "taxi": [(0, 12), (5, 6)],
    "autoescuela": [(0, None), (2, 12), (5, 6)],
}


def sumar_meses(d, n):
    m = d.year * 12 + d.month - 1 + n
    y, mes = divmod(m, 12)
    mes += 1
    for dia in (d.day, 30, 29, 28):
        try:
            return dt.date(y, mes, dia)
        except ValueError:
            continue
    raise ValueError


def _fecha(s, campo, obligatoria=True):
    if s in (None, ""):
        if obligatoria:
            raise ValueError(campo)
        return None
    try:
        d = dt.date.fromisoformat(s)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not (dt.date(1950, 1, 1) <= d <= dt.date(2100, 12, 31)):
        raise ValueError(campo)
    return d


def _banda(tipo, matricula, base):
    """(umbral en años, meses) de la banda que corresponde a la antigüedad en la fecha base."""
    actual = TIPOS[tipo][0]
    for u, meses in TIPOS[tipo]:
        if base >= sumar_meses(matricula, 12 * u):
            actual = (u, meses)
    return actual


def detalle(tipo, fecha_matriculacion, fecha_ultima_itv="", vencimiento_anterior=""):
    if tipo not in TIPOS:
        raise ValueError("tipo")
    m = _fecha(fecha_matriculacion, "fecha_matriculacion")
    u = _fecha(fecha_ultima_itv, "fecha_ultima_itv", False)
    e = _fecha(vencimiento_anterior, "vencimiento_anterior", False)
    bandas = TIPOS[tipo]
    if u is None:
        u0, meses0 = bandas[0]
        if meses0 is not None:
            meses = meses0
        else:
            meses = 12 * bandas[1][0]
        proxima = sumar_meses(m, meses)
        return {"proxima": proxima.isoformat(), "meses": meses, "base": m.isoformat(), "regla_30_dias": 0,
                "frecuencia_meses": meses0 if meses0 is not None else bandas[1][1], "primera": 1, "edad_anios": 0}
    if u < m:
        raise ValueError("fecha_ultima_itv")
    base, regla = u, 0
    if e is not None and e - dt.timedelta(days=30) <= u <= e:
        base, regla = e, 1
    umbral, frec = _banda(tipo, m, base)
    if frec is None:       # fecha anterior a la primera ITV obligatoria
        raise ValueError("fecha_ultima_itv")
    proxima = sumar_meses(base, frec)
    meses = frec
    edad = base.year - m.year - ((base.month, base.day) < (m.month, m.day))
    return {"proxima": proxima.isoformat(), "meses": meses, "base": base.isoformat(), "regla_30_dias": regla,
            "frecuencia_meses": frec, "primera": 0, "edad_anios": edad}


def calcular(tipo, fecha_matriculacion, fecha_ultima_itv="", vencimiento_anterior=""):
    """Meses entre la fecha de base (matriculación o ITV) y la próxima ITV."""
    return detalle(tipo, fecha_matriculacion, fecha_ultima_itv, vencimiento_anterior)["meses"]
