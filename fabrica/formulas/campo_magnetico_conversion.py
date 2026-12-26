"""Conversión de inducción (densidad de flujo) magnética entre tesla y sus submúltiplos, gauss y gamma.

Fuentes: NIST SP 811, apéndice B.8 (gauss 1,0 E-04 T; gamma 1,0 E-09 T) y BIPM, SI Brochure, tabla 4 (tesla).
La misma lógica está en fabrica/calculadoras/campo_magnetico_conversion/puro.js.
"""
from fractions import Fraction as F

FAMILIAS = {'induccion': ['T', 'mT', 'uT', 'nT', 'kG', 'G', 'mG', 'gamma']}
# valor de cada unidad en la unidad SI de su familia
FACTOR = {
    'T': F(1),
    'mT': F(1, 10**3),
    'uT': F(1, 10**6),
    'nT': F(1, 10**9),
    'kG': F(1, 10),
    'G': F(1, 10**4),
    'mG': F(1, 10**7),
    'gamma': F(1, 10**9),
}
LIMITE = 1e12


def detalle(valor, de, a):
    familia = next((f for f in FAMILIAS.values() if isinstance(de, str) and de in f), None)
    if familia is None:
        raise ValueError("de")
    if not isinstance(a, str) or a not in familia:
        raise ValueError("a")
    if isinstance(valor, bool) or not isinstance(valor, (int, float)) or not 0 <= valor <= LIMITE:
        raise ValueError("valor")
    base = F(valor) * FACTOR[de]
    todas = {u: float(base / FACTOR[u]) for u in familia}
    return {**todas, "resultado": todas[a], "todas": todas}


def calcular(valor, de, a):
    """Valor convertido de la unidad «de» a la unidad «a»."""
    return detalle(valor, de, a)["resultado"]
