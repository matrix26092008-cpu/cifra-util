"""Conversión de presión entre bar, kPa y psi (libra-fuerza por pulgada cuadrada) con definiciones exactas.

Fuentes:
  BOE, Real Decreto 2032/2009 (BOE-A-2010-927), tabla 8: 1 bar = 0,1 MPa = 100 kPa = 10^5 Pa.
  BIPM, «The International System of Units (SI)», 9.ª edición, tabla 8: 1 bar = 0,1 MPa = 10^5 Pa.
  NIST SP 811, apéndice B.8: 1 bar = 1,0·10^5 Pa; 1 psi = 6,894 757 kPa (valor redondeado a 7 cifras).
  Valor exacto del psi: 1 lbf = 0,453 592 37 kg · 9,806 65 m/s² = 4,448 221 615 260 5 N (exacto), 1 in = 0,0254 m,
  1 psi = 1 lbf / (0,0254 m)² = 6894,757 293 168… Pa (NIST SP 811 B.8: lb = 0,453 592 37 kg; kgf = 9,806 65 N).
"""
from fractions import Fraction as F

# pascales que vale una unidad
LBF = F("0.45359237") * F("9.80665")  # newton (libra · gravedad normal)
FACTOR = {"bar": F(100000), "kpa": F(1000), "psi": LBF / F("0.0254") ** 2}
ORDEN = ('bar', 'kpa', 'psi')
LIMITE = 1e6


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
    """Valor convertido de la unidad «de» a la unidad «a»."""
    return detalle(valor, de, a)["resultado"]
