"""Decimal ↔ fracción irreducible (incluye decimales periódicos con notación entre paréntesis).

Fuente: currículos oficiales de Matemáticas (RD 217/2022, GOV.UK national curriculum, Common Core 8.NS.A.1, programme de
cycle 4, DM 254/2012). Aritmética elemental:
  decimal exacto  a,b            = (a b) / 10^k           (k = cifras decimales)
  periódico       a,b(c)         = ((a b c) − (a b)) / (10^k · (10^m − 1))   (k = cifras antes del periodo, m = cifras del periodo)
  fracción        n/d            → se divide por el mcd(|n|, d); el decimal sale de la división larga (se detecta el periodo
                                   cuando se repite un resto).
Modos: «decimal» (valor = texto con coma o punto; el periodo va entre paréntesis, p. ej. 0.(3) o 1.2(45)) y «fraccion»
(num = entero, den = entero positivo). La misma lógica está en fabrica/calculadoras/decimal_fraccion/puro.js.
"""
import re
from fractions import Fraction
from math import gcd

_LIM_CIFRAS = 15          # cifras totales (enteras + decimales + periodo) del decimal escrito
_LIM_NUM = 10 ** 12       # |numerador| máximo en modo fracción
_LIM_DEN = 10 ** 6        # denominador máximo en modo fracción
_MOSTRAR = 40             # cifras decimales que se muestran como máximo en el resultado
_PAT = re.compile(r"^(-)?(\d+)(?:[.,](\d*)(?:\((\d+)\))?)?$")


def _entero(x, campo, lo, hi):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if v != v or v != int(v) or v < lo or v > hi:
        raise ValueError(campo)
    return int(v)


def _de_decimal(valor):
    if not isinstance(valor, str):
        raise ValueError("valor")
    m = _PAT.match(valor.strip().replace(" ", ""))
    if not m:
        raise ValueError("valor")
    neg, ent, ante, per = m.group(1), m.group(2), m.group(3) or "", m.group(4) or ""
    if len(ent) + len(ante) + len(per) > _LIM_CIFRAS:
        raise ValueError("largo")
    k, mm = len(ante), len(per)
    if mm:
        n = int(ent + ante + per) - int(ent + ante)
        d = 10 ** k * (10 ** mm - 1)
    else:
        n = int(ent + ante)
        d = 10 ** k
    return (-n if neg else n), d


def _a_decimal(n, d):
    """Texto del decimal de n/d (d > 0) con el periodo entre paréntesis; devuelve (texto, antiperiodo, periodo, truncado)."""
    neg, n = n < 0, abs(n)
    q, r = divmod(n, d)
    vistos, dig = {}, []
    while r and r not in vistos:
        vistos[r] = len(dig)
        r *= 10
        dig.append(str(r // d))
        r %= d
    if r == 0:
        ante, per = "".join(dig), ""
    else:
        ante, per = "".join(dig[:vistos[r]]), "".join(dig[vistos[r]:])
    la, lp = len(ante), len(per)
    trunc = False
    if la + lp > _MOSTRAR:
        trunc = True
        if la >= _MOSTRAR:
            ante, per_txt = ante[:_MOSTRAR], ""
        else:
            per_txt = per[:_MOSTRAR - la]
        txt = str(q) + "." + ante + ("(" + per_txt + "…)" if per_txt else "…")
    else:
        txt = str(q) + ("." + ante + ("(" + per + ")" if per else "") if (ante or per) else "")
    return ("-" if neg and n else "") + txt, la, lp, trunc


def detalle(modo, valor=None, num=None, den=None):
    if modo == "decimal":
        n, d = _de_decimal(valor)
    elif modo == "fraccion":
        n = _entero(num, "num", -_LIM_NUM, _LIM_NUM)
        d = _entero(den, "den", 1, _LIM_DEN)
    else:
        raise ValueError("modo")
    g = gcd(abs(n), d) or d
    nr, dr = n // g, d // g
    texto, la, lp, trunc = _a_decimal(nr, dr)
    return {
        "resultado": float(Fraction(nr, dr)),
        "num": nr,
        "den": dr,
        "mcd": g,
        "entero": abs(nr) // dr,
        "resto": abs(nr) % dr,
        "negativo": nr < 0,
        "decimal": texto,
        "periodico": lp > 0,
        "long_antiperiodo": la,
        "long_periodo": lp,
        "truncado": trunc,
    }


def calcular(modo, valor=None, num=None, den=None):
    """Valor numérico de la fracción (o del decimal) como número decimal."""
    return detalle(modo, valor, num, den)["resultado"]
