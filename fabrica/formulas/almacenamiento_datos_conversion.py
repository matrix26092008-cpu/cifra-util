"""Conversión de cantidades de datos entre bit, byte, múltiplos decimales (kB, MB, GB, TB) y binarios (KiB, MiB, GiB, TiB).

Fuentes:
  NIST, «Prefixes for binary multiples» (https://physics.nist.gov/cuu/Units/binary.html): 1 B = 8 bit, 1 MB = 10^6 B,
  1 MiB = 2^20 B, 1 GB = 10^9 B, 1 GiB = 2^30 B; prefijos kibi, mebi, gibi, tebi de la CEI.
  BIPM, SI Brochure, capítulo 3, y BOE, Real Decreto 2032/2009: los prefijos SI son potencias de 10; 1 KiB = 1024 B.
Todo se pasa por el byte con factores exactos (fracciones).
"""
from fractions import Fraction as F

# bytes que vale una unidad
FACTOR = {
    "bit": F(1, 8),
    "B": F(1),
    "kB": F(10**3),
    "MB": F(10**6),
    "GB": F(10**9),
    "TB": F(10**12),
    "KiB": F(2**10),
    "MiB": F(2**20),
    "GiB": F(2**30),
    "TiB": F(2**40),
}
ORDEN = ("bit", "B", "kB", "MB", "GB", "TB", "KiB", "MiB", "GiB", "TiB")
LIMITE = 1e15


def detalle(valor, de, a):
    if not isinstance(de, str) or de not in FACTOR:
        raise ValueError("de")
    if not isinstance(a, str) or a not in FACTOR:
        raise ValueError("a")
    if isinstance(valor, bool) or not isinstance(valor, (int, float)) or valor != valor or not 0 <= valor <= LIMITE:
        raise ValueError("valor")
    base = F(valor) * FACTOR[de]
    todas = {u: float(base / FACTOR[u]) for u in ORDEN}
    todas["resultado"] = todas[a]
    return todas


def calcular(valor, de, a):
    """Cantidad de datos convertida de la unidad «de» a la unidad «a»."""
    return detalle(valor, de, a)["resultado"]
