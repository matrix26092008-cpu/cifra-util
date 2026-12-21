"""Potencias y raíces (cuadrada, cúbica y n-ésima).

Fuente: currículo oficial de Matemáticas de cada país (p. ej. Real Decreto 217/2022, ESO, BOE-A-2022-4975: potenciación y
«elevar al cuadrado y extraer la raíz cuadrada»). Aritmética elemental:
  potencia:  a^n = a·a·…·a (n factores) si n > 0;  a^0 = 1 (a ≠ 0);  a^(−n) = 1/a^n (a ≠ 0)
  raíz:      ⁿ√x = y  ⇔  y^n = x  (índice n entero ≥ 2; si n es par, x ≥ 0; si n es impar, x puede ser negativo)
Modos: «potencia» (a = base, n = exponente entero de −100 a 100) y «raiz» (a = radicando, n = índice entero de 2 a 100).
La misma lógica está en fabrica/calculadoras/potencias_raices/puro.js.
"""
import math

_MAXIMO = 1e300
_MODOS = ("potencia", "raiz")


def _num(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v):
        raise ValueError(campo)
    return v


def _entero(x, campo, lo, hi):
    v = _num(x, campo)
    if v != int(v) or v < lo or v > hi:
        raise ValueError(campo)
    return int(v)


def detalle(modo, a=None, n=None):
    if modo not in _MODOS:
        raise ValueError("modo")
    a = _num(a, "a")
    if abs(a) > 1e12:
        raise ValueError("a")
    if modo == "potencia":
        n = _entero(n, "n", -100, 100)
        if a == 0 and n <= 0:
            raise ValueError("indef")
        try:
            r = a ** n
        except OverflowError:
            raise ValueError("desborde")
        if abs(r) > _MAXIMO or (r == 0 and a != 0):
            raise ValueError("desborde")
        return {"resultado": r, "exponente_negativo": n < 0}
    n = _entero(n, "n", 2, 100)
    if a < 0 and n % 2 == 0:
        raise ValueError("raiz_par")
    r = abs(a) ** (1.0 / n)
    if a < 0:
        r = -r
    k = round(r)
    entera = a == int(a) and k ** n == int(a)
    if entera:
        r = float(k)
    return {"resultado": r, "raiz_entera": entera, "inferior": math.floor(r + 1e-12) if not entera else k,
            "superior": math.ceil(r - 1e-12) if not entera else k, "comprobacion": r ** n}


def calcular(modo, a=None, n=None):
    """Valor de la potencia a^n o de la raíz de índice n de a."""
    return detalle(modo, a, n)["resultado"]
