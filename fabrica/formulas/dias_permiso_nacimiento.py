"""Semanas del permiso por nacimiento y cuidado de menor (suspensión del contrato) y fechas límite. Solo semanas y fechas, sin importes.

Fuente: Estatuto de los Trabajadores (Real Decreto Legislativo 2/2015), art. 48.4 y 48.6, texto consolidado del BOE
(BOE-A-2015-11430, última actualización publicada el 25/11/2026; abierto y leído el 19/12/2026):
  https://www.boe.es/buscar/act.php?id=BOE-A-2015-11430
 - 48.4: el nacimiento suspende el contrato de cada progenitor «durante veinte semanas»; con una única persona progenitora
   (monoparentalidad), «treinta y cuatro semanas». Reparto por progenitor: a) seis semanas ininterrumpidas inmediatamente
   posteriores al parto, obligatorias y a jornada completa; b) once semanas (veintidós en monoparentalidad) que se ejercen desde
   que acaba la suspensión obligatoria «hasta que el hijo o la hija cumpla doce meses»; c) tres semanas (seis en monoparentalidad)
   «hasta que el hijo o la hija cumpla los ocho años».
 - 48.6: discapacidad del hijo o hija: «duración adicional de dos semanas, una para cada una de las personas progenitoras»;
   «igual ampliación procederá» en el nacimiento múltiple «por cada hijo o hija distinta del primero»; con una única persona
   progenitora, esta «podrá disfrutar de las ampliaciones completas» (las dos semanas de cada ampliación).
Fechas (Código Civil, art. 5, BOE-A-1889-4763): plazos por días, el día inicial queda excluido; plazos por meses o años, de fecha
a fecha, y si el mes de vencimiento no tiene el día equivalente, vence el último día del mes.
    semanas por persona = 6 + (11 | 22) + (3 | 6) + ampliación;  ampliación = (1 si hay discapacidad + hijos − 1) · (1 | 2)
Convención de la calculadora: seis semanas = 42 días naturales contados desde el día siguiente al parto. No incluye el
hospitalizado tras el parto (hasta trece semanas más, art. 48.4), la anticipación de cuatro semanas, los supuestos de adopción
ni el trabajo a tiempo parcial. La misma lógica está en fabrica/calculadoras/dias_permiso_nacimiento/puro.js.
"""
import calendar
import re
from datetime import date, timedelta

_RX = re.compile(r"^(\d{4})-(\d{2})-(\d{2})$")
MIN, MAX = date(2000, 1, 1), date(2090, 12, 31)


def _fecha(txt):
    m = _RX.match(txt) if isinstance(txt, str) else None
    if not m:
        raise ValueError("fecha_nacimiento")
    try:
        d = date(int(m[1]), int(m[2]), int(m[3]))
    except ValueError:
        raise ValueError("fecha_nacimiento") from None
    if not MIN <= d <= MAX:
        raise ValueError("fecha_nacimiento")
    return d


def _mas_anios(d, k):
    dia = min(d.day, calendar.monthrange(d.year + k, d.month)[1])
    return date(d.year + k, d.month, dia)


def _entero(x, campo, lo, hi):
    if isinstance(x, bool) or not isinstance(x, (int, float)) or x != int(x) or not lo <= x <= hi:
        raise ValueError(campo)
    return int(x)


def detalle(fecha_nacimiento, monoparental=0, hijos=1, discapacidad=0):
    nac = _fecha(fecha_nacimiento)
    mono = _entero(monoparental, "monoparental", 0, 1)
    n = _entero(hijos, "hijos", 1, 10)
    disc = _entero(discapacidad, "discapacidad", 0, 1)
    f = 2 if mono else 1
    obligatorias = 6
    voluntarias = 11 * f
    hasta_8 = 3 * f
    ampliaciones = disc + n - 1
    ampliacion = ampliaciones * f
    total = obligatorias + voluntarias + hasta_8 + ampliacion
    return {"semanas_obligatorias": obligatorias, "semanas_hasta_12_meses": voluntarias, "semanas_hasta_8_anios": hasta_8,
            "semanas_ampliacion": ampliacion, "semanas_por_persona": total, "dias_por_persona": total * 7,
            "semanas_familia": total if mono else 2 * total,
            "fecha_nacimiento": nac.isoformat(),
            "fin_obligatorias": (nac + timedelta(days=42)).isoformat(),
            "limite_12_meses": _mas_anios(nac, 1).isoformat(),
            "limite_8_anios": _mas_anios(nac, 8).isoformat()}


def calcular(fecha_nacimiento, monoparental=0, hijos=1, discapacidad=0):
    """Semanas de suspensión del contrato por nacimiento y cuidado de menor para cada persona progenitora."""
    return detalle(fecha_nacimiento, monoparental, hijos, discapacidad)["semanas_por_persona"]
