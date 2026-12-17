"""Días hábiles entre dos fechas: lunes a viernes menos los festivos nacionales del calendario laboral oficial.

Fuentes (BOE, abiertas y leídas el 17/12/2026):
- Resolución de 17 de octubre de 2025, de la Dirección General de Trabajo, por la que se publica la relación de fiestas
  laborales para el año 2026 (BOE-A-2025-21667, BOE de 28/10/2025).
- Resolución de 8 de octubre de 2026, de la Dirección General de Trabajo, por la que se publica relación de fiestas laborales
  para el año 2027 (BOE-A-2026-21254, BOE de 13/10/2026).
Se usan solo las fiestas que figuran en las 19 columnas (17 comunidades autónomas, Ceuta y Melilla) del anexo, es decir, las
que en ese año se celebran en todo el territorio. Las fiestas autonómicas, sustituciones y locales NO se incluyen: el usuario
puede añadir las suyas con `festivos_extra`.

    2026: 1-1, 6-1, 3-4, 1-5, 15-8 (sábado), 12-10, 8-12, 25-12
    2027: 1-1, 6-1, 26-3, 1-5 (sábado), 12-10, 1-11, 6-12, 8-12, 25-12

días hábiles = días entre las dos fechas (con o sin los extremos) que no son sábado, domingo, festivo nacional ni festivo extra.
Fechas AAAA-MM-DD entre 2026-01-01 y 2027-12-31 (los años cuyo calendario está publicado). La misma lógica está en
fabrica/calculadoras/dias_habiles_entre_fechas/puro.js.
"""
import re
from datetime import date, timedelta

_RX = re.compile(r"^(\d{4})-(\d{2})-(\d{2})$")
MIN, MAX = date(2026, 1, 1), date(2027, 12, 31)
FESTIVOS_NACIONALES = {
    date(2026, 1, 1), date(2026, 1, 6), date(2026, 4, 3), date(2026, 5, 1), date(2026, 8, 15), date(2026, 10, 12),
    date(2026, 12, 8), date(2026, 12, 25),
    date(2027, 1, 1), date(2027, 1, 6), date(2027, 3, 26), date(2027, 5, 1), date(2027, 10, 12), date(2027, 11, 1),
    date(2027, 12, 6), date(2027, 12, 8), date(2027, 12, 25),
}


def _fecha(txt, campo):
    m = _RX.match(txt) if isinstance(txt, str) else None
    if not m:
        raise ValueError(campo)
    try:
        d = date(int(m[1]), int(m[2]), int(m[3]))
    except ValueError:
        raise ValueError(campo) from None
    if not MIN <= d <= MAX:
        raise ValueError(campo)
    return d


def _extras(valor):
    if valor in (None, ""):
        return set()
    items = [t for t in re.split(r"[\s,;]+", valor) if t] if isinstance(valor, str) else list(valor)
    if len(items) > 400:
        raise ValueError("festivos_extra")
    try:
        return {_fecha(t, "festivos_extra") for t in items}
    except ValueError:
        raise ValueError("festivos_extra") from None


def _marca(v, campo):
    if v in ("", None):
        return 1
    if v not in (0, 1, "0", "1"):
        raise ValueError(campo)
    return int(v)


def detalle(fecha_inicio, fecha_fin, incluir_inicio=1, incluir_fin=1, festivos_extra=None):
    a, b = _fecha(fecha_inicio, "fecha_inicio"), _fecha(fecha_fin, "fecha_fin")
    ii, ifin = _marca(incluir_inicio, "incluir_inicio"), _marca(incluir_fin, "incluir_fin")
    extras = _extras(festivos_extra)
    sentido = 0 if a == b else (1 if a < b else -1)
    if a > b:
        a, b, ii, ifin = b, a, ifin, ii
    habiles = naturales = finde = fest = ext = 0
    meses = {}
    d = a
    while d <= b:
        if not ((d == a and not ii) or (d == b and not ifin)):
            naturales += 1
            clave = d.strftime("%Y-%m")
            meses.setdefault(clave, 0)
            if d.isoweekday() >= 6:
                finde += 1
            elif d in FESTIVOS_NACIONALES:
                fest += 1
            elif d in extras:
                ext += 1
            else:
                habiles += 1
                meses[clave] += 1
        d += timedelta(days=1)
    return {"habiles": habiles, "naturales": naturales, "fines_semana": finde, "festivos": fest, "extras": ext,
            "sentido": sentido, "fecha_inicio": a.isoformat(), "fecha_fin": b.isoformat(),
            "meses": [[k, v] for k, v in meses.items()]}


def calcular(fecha_inicio, fecha_fin, incluir_inicio=1, incluir_fin=1, festivos_extra=None):
    """Número de días hábiles; el resto de salidas va en detalle()."""
    return detalle(fecha_inicio, fecha_fin, incluir_inicio, incluir_fin, festivos_extra)["habiles"]
