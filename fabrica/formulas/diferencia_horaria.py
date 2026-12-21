"""Diferencia horaria entre dos ciudades y hora que es allí, con la base de datos de zonas horarias IANA.

Fuente de las reglas de hora: IANA Time Zone Database (https://www.iana.org/time-zones): «contains code and data that represent
the history of local time for many representative locations worldwide» y se actualiza para reflejar los cambios de «UTC offsets,
and daylight-saving rules». Aquí se lee con `zoneinfo` (Python) y con `Intl.DateTimeFormat` + `timeZone` (JavaScript, página).
Fuentes de la hora oficial de cada país: ver `formulas_calculadoras.json` (España: BOE, Real Decreto 236/2002; EE. UU.: NIST;
Reino Unido: legislation.gov.uk, Summer Time Act 1972; Alemania: PTB; Francia: SYRTE, Observatoire de Paris).

    hora en destino = hora local de origen − desfase de origen + desfase de destino   (desfases respecto a UTC en esa fecha y hora)
    diferencia horaria = desfase de destino − desfase de origen

Fecha entre 2000-01-01 y 2050-12-31. Una hora local que no existe (salto de primavera) da error «hora»; una hora que se
repite (retroceso de otoño) se toma en su primera aparición y se marca `ambigua`. La misma lógica está en
fabrica/calculadoras/diferencia_horaria/puro.js.
"""
import re
from datetime import date, datetime, timezone
from zoneinfo import ZoneInfo

ZONAS = (
    "Europe/Madrid", "Atlantic/Canary", "Europe/London", "Europe/Lisbon", "Europe/Paris", "Europe/Berlin", "Europe/Rome",
    "Europe/Athens", "Europe/Istanbul", "Europe/Moscow", "Africa/Cairo", "Africa/Lagos", "Africa/Johannesburg", "Asia/Dubai",
    "Asia/Kolkata", "Asia/Kathmandu", "Asia/Bangkok", "Asia/Shanghai", "Asia/Tokyo", "Australia/Sydney", "Pacific/Auckland",
    "Pacific/Honolulu", "America/Anchorage", "America/Los_Angeles", "America/Denver", "America/Phoenix", "America/Chicago",
    "America/New_York", "America/Toronto", "America/St_Johns", "America/Mexico_City", "America/Bogota", "America/Lima",
    "America/Santiago", "America/Argentina/Buenos_Aires", "America/Sao_Paulo",
)
_RX_F = re.compile(r"^(\d{4})-(\d{2})-(\d{2})$")
_RX_H = re.compile(r"^(\d{2}):(\d{2})$")
MIN, MAX = date(2000, 1, 1), date(2050, 12, 31)


def _zona(z, campo):
    if z not in ZONAS:
        raise ValueError(campo)
    return ZoneInfo(z)


def detalle(origen, destino, fecha, hora):
    zo, zd = _zona(origen, "origen"), _zona(destino, "destino")
    m = _RX_F.match(fecha) if isinstance(fecha, str) else None
    if not m:
        raise ValueError("fecha")
    try:
        f = date(int(m[1]), int(m[2]), int(m[3]))
    except ValueError:
        raise ValueError("fecha") from None
    if not MIN <= f <= MAX:
        raise ValueError("fecha")
    h = _RX_H.match(hora) if isinstance(hora, str) else None
    if not h or int(h[1]) > 23 or int(h[2]) > 59:
        raise ValueError("hora")
    local = datetime(f.year, f.month, f.day, int(h[1]), int(h[2]))
    dt = local.replace(tzinfo=zo)  # fold=0: primera aparición si la hora se repite
    utc = dt.astimezone(timezone.utc)
    if utc.astimezone(zo).replace(tzinfo=None) != local:
        raise ValueError("hora")  # hora que no existe (salto de primavera)
    ambigua = 1 if dt.replace(fold=1).utcoffset() != dt.utcoffset() else 0
    off_o = int(dt.utcoffset().total_seconds() // 60)
    dest = utc.astimezone(zd)
    off_d = int(dest.utcoffset().total_seconds() // 60)
    return {
        "diferencia_horas": (off_d - off_o) / 60,
        "diferencia_min": off_d - off_o,
        "desfase_origen_min": off_o,
        "desfase_destino_min": off_d,
        "hora_destino": dest.strftime("%H:%M"),
        "fecha_destino": dest.strftime("%Y-%m-%d"),
        "dia_relativo": (dest.date() - f).days,
        "ambigua": ambigua,
    }


def calcular(origen, destino, fecha, hora):
    """Diferencia horaria en horas (destino − origen) en esa fecha y hora."""
    return detalle(origen, destino, fecha, hora)["diferencia_horas"]
