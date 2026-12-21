"""Tiempo de descarga de un archivo a partir de su tamaño y de la velocidad de la conexión.

Fuente: NIST, «Definitions of the SI units: The binary prefixes» (physics.nist.gov/cuu/Units/binary.html): 1 B = 2^3 bit = 8 bit;
1 kbit = 10^3 bit = 1000 bit; 1 MB = 10^6 B = 1 000 000 B; 1 GB = 10^9 B; 1 MiB = 2^20 B = 1 048 576 B; 1 GiB = 2^30 B =
1 073 741 824 B (prefijos binarios de la IEC 60027-2). NIST SP 811 (2008), nota 5: los prefijos SI son potencias de 10
(un kilobit son 1000 bits). Un TB son 10^12 B por el mismo criterio SI.

    bits del archivo   = tamaño · (bytes de la unidad) · 8
    bits/s efectivos   = velocidad · (bits por segundo de la unidad) · eficiencia / 100
    tiempo (s)         = bits del archivo / bits/s efectivos
La eficiencia es el porcentaje de la velocidad de la conexión que realmente se aprovecha (lo decide quien usa la calculadora).
"""
BYTES = {"MB": 10 ** 6, "GB": 10 ** 9, "TB": 10 ** 12, "MiB": 2 ** 20, "GiB": 2 ** 30}
BITS_S = {"Mbit/s": 10 ** 6, "Gbit/s": 10 ** 9, "MB/s": 8 * 10 ** 6}
VELOCIDADES_TABLA = (10, 50, 100, 300, 600, 1000)   # Mbit/s


def _tiempo(bits, velocidad_bps):
    return bits / velocidad_bps


def detalle(tamano, unidad_tamano, velocidad, unidad_velocidad, eficiencia=100):
    num = (int, float)
    if isinstance(tamano, bool) or not isinstance(tamano, num) or not (0 < tamano <= 10 ** 6) or unidad_tamano not in BYTES:
        raise ValueError("tamano")
    if isinstance(velocidad, bool) or not isinstance(velocidad, num) or not (0 < velocidad <= 10 ** 6) or unidad_velocidad not in BITS_S:
        raise ValueError("velocidad")
    if isinstance(eficiencia, bool) or not isinstance(eficiencia, num) or not (1 <= eficiencia <= 100):
        raise ValueError("eficiencia")
    bits = tamano * BYTES[unidad_tamano] * 8
    bps = velocidad * BITS_S[unidad_velocidad] * eficiencia / 100
    s = _tiempo(bits, bps)
    return {
        "segundos": s, "horas": s / 3600, "minutos": s / 60,
        "velocidad_efectiva_mb_s": bps / 8 / 10 ** 6,
        "velocidad_efectiva_mbit_s": bps / 10 ** 6,
        "tabla": [{"mbit_s": v, "segundos": _tiempo(bits, v * 10 ** 6 * eficiencia / 100)} for v in VELOCIDADES_TABLA],
    }


def calcular(tamano, unidad_tamano, velocidad, unidad_velocidad, eficiencia=100):
    """Segundos que tarda la descarga."""
    return detalle(tamano, unidad_tamano, velocidad, unidad_velocidad, eficiencia)["segundos"]
