"""Redondeo a un número de decimales o de cifras significativas, con el error cometido.

Fuente: currículo oficial de Matemáticas (o de Física) de cada país (p. ej. Comunidad de Madrid, Decreto 65/2022, 3.º de
ESO: «error asociado al redondeo de un número decimal: concepto de cifras significativas y cálculo de los errores
absoluto y relativo»). Convención escolar: se mira la primera cifra que se quita; si es 5 o más, se suma uno a la última
que se conserva (en valor absoluto). Aritmética decimal exacta, sin coma flotante binaria.
  modo "decimales":     se conservan n decimales (0 ≤ n ≤ 12).
  modo "significativas": se conservan n cifras contando desde la primera distinta de 0 (1 ≤ n ≤ 15).
  error absoluto = |redondeado − original|; error relativo = absoluto/|original| (no existe si el original es 0);
  cota = media unidad de la última posición conservada.
El número se da como texto («0,004560»), con punto o coma decimal; es 0 o su valor absoluto está entre 1e-12 y 1e13,
con 30 cifras como máximo.
La misma lógica está en fabrica/calculadoras/redondeo_cifras_significativas/puro.js.
"""
import re
from decimal import Decimal, ROUND_HALF_UP, localcontext

PATRON = re.compile(r"^[+-]?(\d+(\.\d*)?|\.\d+)([eE][+-]?\d{1,2})?$")


def _numero(x):
    if isinstance(x, bool) or x is None:
        raise ValueError("numero")
    s = str(x).strip().replace("−", "-").replace(",", ".")
    if not PATRON.match(s) or sum(ch.isdigit() for ch in re.split("[eE]", s)[0]) > 30:
        raise ValueError("numero")
    d = Decimal(s)
    if d != 0 and not (Decimal("1e-12") <= abs(d) < Decimal("1e13")):
        raise ValueError("numero")
    return d


def _entero(x, lo, hi, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not (lo <= v <= hi) or v != int(v):
        raise ValueError(campo)
    return int(v)


def detalle(numero=None, modo="decimales", cifras=None):
    if modo not in ("decimales", "significativas"):
        raise ValueError("modo")
    d = _numero(numero)
    n = _entero(cifras, 0, 12, "cifras") if modo == "decimales" else _entero(cifras, 1, 15, "cifras_sig")
    with localcontext() as ctx:
        ctx.prec = 80

        def red(q):
            return d.quantize(Decimal(1).scaleb(q), rounding=ROUND_HALF_UP)

        if modo == "decimales":
            q = -n
            r = red(q)
        elif d == 0:
            q, r = 0, Decimal(0)
        else:
            q = d.adjusted() - n + 1
            r = red(q)
            if r.adjusted() > d.adjusted():   # 9,96 a 2 cifras es 10, no 10,0
                q = r.adjusted() - n + 1
                r = red(q)
        if r == 0:
            r = abs(r)
        ea = abs(r - d)
        texto = format(r if q < 0 else r.quantize(Decimal(1)), "f")
        if r == 0:
            mantisa, exponente = "0", 0
        else:
            cifs = "".join(map(str, r.as_tuple().digits)).lstrip("0")
            if modo == "decimales":
                cifs = cifs or "0"
            else:
                cifs = cifs[:n]
            exponente = r.adjusted()
            mantisa = ("-" if r < 0 else "") + cifs[0] + ("." + cifs[1:] if len(cifs) > 1 else "")
        relativo = None if d == 0 else float(ea) / float(abs(d))
        return {"redondeado": float(r), "texto": texto, "error_absoluto": float(ea), "error_relativo": relativo,
                "error_porcentual": None if relativo is None else 100 * relativo,
                "cota": float(Decimal(5).scaleb(q - 1)), "posicion": q,
                "sentido": 0 if r == d else (1 if r > d else -1), "mantisa": mantisa, "exponente": exponente}


def calcular(numero=None, modo="decimales", cifras=None):
    """Número redondeado."""
    return detalle(numero, modo, cifras)["redondeado"]
