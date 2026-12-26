"""Conversión de longitud entre unidades del SI, usuales (pulgada, pie, yarda, milla) y milla náutica.

Fuentes: NIST SP 811, apéndice B.8 (inch 2,54 E-02 m; foot 3,048 E-01 m; yard 9,144 E-01 m; mile 1,609 344 E+03 m;
mile, nautical 1,852 E+03 m) y BIPM, SI Brochure, tabla 8 (1 nautical mile = 1852 m).
La misma lógica está en fabrica/calculadoras/longitud_conversion/puro.js.
"""
from fractions import Fraction as F

FAMILIAS = {'longitud': ['mm', 'cm', 'm', 'km', 'in', 'ft', 'yd', 'mi', 'nmi']}
# valor de cada unidad en la unidad SI de su familia
FACTOR = {
    'mm': F(1, 1000),
    'cm': F(1, 100),
    'm': F(1),
    'km': F(1000),
    'in': F("0.0254"),
    'ft': F("0.3048"),
    'yd': F("0.9144"),
    'mi': F("1609.344"),
    'nmi': F(1852),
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
