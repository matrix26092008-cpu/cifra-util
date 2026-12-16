"""Conversión entre números arábigos y números romanos (1 a 3999).

Fuente: Real Decreto 126/2014 (currículo básico de Educación Primaria, BOE-A-2014-2222), Matemáticas, bloque 2:
«La numeración romana» y criterio 1.1 «Identifica los números romanos aplicando el conocimiento a la comprensión de
dataciones» (norma sustituida por el Real Decreto 157/2022; se cita como fuente oficial del contenido). El BOE no
detalla las reglas de escritura: se aplica la convención estándar de la numeración romana, que es la convención de esta
calculadora: símbolos I=1, V=5, X=10, L=50, C=100, D=500, M=1000; se escriben de mayor a menor valor y se suman; I, X y C
pueden restar delante del símbolo de valor 5 o 10 veces mayor (IV, IX, XL, XC, CD, CM); ningún símbolo I, X, C o M se repite
más de tres veces seguidas; V, L y D no se repiten. Rango 1–3999 (sin barras de multiplicación).
"""
import re

_VALORES = ((1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"),
            (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I"))
_VALOR = dict(zip("IVXLCDM", (1, 5, 10, 50, 100, 500, 1000)))
_ROMANO = re.compile(r"^M{0,3}(CM|CD|D?C{0,3})(XC|XL|L?X{0,3})(IX|IV|V?I{0,3})$")


def a_romano(n):
    r = ""
    for v, s in _VALORES:
        while n >= v:
            r += s
            n -= v
    return r


def desde_romano(t):
    total = 0
    for i, ch in enumerate(t):
        v = _VALOR[ch]
        total += -v if i + 1 < len(t) and _VALOR[t[i + 1]] > v else v
    return total


def detalle(valor):
    if isinstance(valor, bool) or valor is None:
        raise ValueError("valor")
    if isinstance(valor, (int, float)):
        if valor != int(valor):
            raise ValueError("valor")
        valor = str(int(valor))
    t = str(valor).strip().upper()
    if re.fullmatch(r"[0-9]+", t):
        n = int(t)
        if not 1 <= n <= 3999:
            raise ValueError("valor")
        return {"numero": n, "romano": a_romano(n), "sentido": "a_romano"}
    if t and _ROMANO.match(t):
        n = desde_romano(t)
        return {"numero": n, "romano": t, "sentido": "a_numero"}
    raise ValueError("valor")


def calcular(valor):
    """Valor numérico (1–3999) del número dado, que puede venir en arábigos o en romanos."""
    return detalle(valor)["numero"]
