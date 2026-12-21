"""Conversión de medidas de cocina (taza, cucharada, cucharadita, onza líquida, pinta) a mililitros y entre sí.

Fuentes:
  NIST Handbook 44 (2023), apéndice C: galón de EE. UU. = 231 in³ = 128 fl oz; 1 cup = 8 fl oz (exacto); 1 tablespoon = 1/2 fl oz (exacto);
  1 teaspoon = 1/3 tablespoon (exacto); 1 pint (liq) = 1/2 quart. NIST SP 811 B.8: 1 gal = 3,785 411 784 L (231 in³ con 1 in = 0,0254 m).
  FDA, 21 CFR 101.9(b)(5)(viii) (etiquetado nutricional): 1 cucharadita = 5 mL, 1 cucharada = 15 mL, 1 taza = 240 mL.
  Legislation.gov.uk, Weights and Measures Act 1985, anexo 1: pinta imperial = 0,568 261 25 dm³; onza líquida imperial = 1/20 pinta.
"""
from fractions import Fraction as F

_GAL = F("3.785411784")  # litros del galón de EE. UU. (231 in³)
# mililitros que vale una unidad
FACTOR = {"ml": F(1), "l": F(1000), "cup": _GAL * 1000 / 16, "cup_fda": F(240), "tbsp": _GAL * 1000 / 256, "tbsp_fda": F(15),
          "tsp": _GAL * 1000 / 768, "tsp_fda": F(5), "floz": _GAL * 1000 / 128, "floz_uk": F("568.26125") / 20,
          "pt": _GAL * 1000 / 8, "pt_uk": F("568.26125")}
ORDEN = ('ml', 'l', 'cup', 'cup_fda', 'tbsp', 'tbsp_fda', 'tsp', 'tsp_fda', 'floz', 'floz_uk', 'pt', 'pt_uk')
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
