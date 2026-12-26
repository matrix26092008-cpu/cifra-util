"""Evaluar una expresión aritmética respetando el orden de las operaciones y mostrando los pasos.

Orden: paréntesis (del más interior, de izquierda a derecha); potencias (en cadena, de derecha a izquierda; el signo
menos se aplica después de la potencia: −3^2 = −9); multiplicaciones y divisiones de izquierda a derecha; sumas y restas
de izquierda a derecha. Analizador propio: no se usa eval. La misma lógica está en
fabrica/calculadoras/orden_operaciones/puro.js.
"""
import math
import re

_OPS = {"+": "+", "-": "-", "−": "-", "–": "-", "*": "*", "×": "*", "·": "*", "x": "*", "X": "*",
        "/": "/", "÷": "/", ":": "/", "^": "^"}
_NUM = re.compile(r"(\d+([.,]\d+)?|[.,]\d+)", re.ASCII)
_CIERRE = {")": "(", "]": "[", "}": "{"}


def _trocear(s):
    if not isinstance(s, str) or len(s) > 120:
        raise ValueError("expr")
    s = s.replace("²", "^2").replace("³", "^3")
    t, pila, espera, i = [], [], True, 0
    while i < len(s):
        c = s[i]
        if c.isspace():
            i += 1
            continue
        m = _NUM.match(s, i)
        if m:
            if not espera:
                raise ValueError("expr")
            v = float(m.group(0).replace(",", "."))
            if not v <= 1e12:
                raise ValueError("grande")
            t.append(v)
            espera = False
            i = m.end()
            continue
        if c in "([{":
            if not espera:
                raise ValueError("implicito")
            pila.append(c)
            t.append("(")
        elif c in _CIERRE:
            if espera:
                raise ValueError("expr")
            if not pila or pila.pop() != _CIERRE[c]:
                raise ValueError("par")
            t.append(")")
        elif c in _OPS:
            op = _OPS[c]
            if espera:
                if op == "-":
                    t.append("neg")
                elif op != "+":
                    raise ValueError("expr")
            else:
                t.append(op)
                espera = True
        else:
            raise ValueError("expr")
        i += 1
    if pila:
        raise ValueError("par")
    if espera:
        raise ValueError("expr")
    return t


def _es_num(x):
    return isinstance(x, float)


def _limpiar(t):
    """Quita paréntesis que rodean un solo número y aplica los signos menos que ya se pueden aplicar."""
    cambio = True
    while cambio:
        cambio = False
        for i, x in enumerate(t):
            sig = t[i + 1] if i + 1 < len(t) else None
            tras = t[i + 2] if i + 2 < len(t) else None
            if x == "(" and _es_num(sig) and tras == ")":
                t[i:i + 3] = [sig]
                cambio = True
                break
            if x == "neg" and _es_num(sig) and tras != "^":
                t[i:i + 2] = [0.0 if sig == 0 else -sig]
                cambio = True
                break


def _operar(a, op, b):
    if op == "+":
        r = a + b
    elif op == "-":
        r = a - b
    elif op == "*":
        r = a * b
    elif op == "/":
        if b == 0:
            raise ValueError("div")
        r = a / b
    else:
        if a == 0 and b < 0:
            raise ValueError("div")
        if (a == 0 and b == 0) or (a < 0 and b != math.floor(b)):
            raise ValueError("pot")
        try:
            r = math.pow(a, b)
        except OverflowError:
            raise ValueError("grande")
    if not abs(r) <= 1e15:
        raise ValueError("grande")
    return 0.0 if r == 0 else r


def _siguiente(t, a, b):
    """Posición del operador que toca dentro del tramo [a, b) sin paréntesis."""
    for i in range(a, b):
        if t[i] == "^":
            j = i
            while True:
                k = j + 1
                while t[k] == "neg":
                    k += 1
                if k + 1 < b and t[k + 1] == "^":
                    j = k + 1
                else:
                    return j
    for ops in (("*", "/"), ("+", "-")):
        for i in range(a, b):
            if t[i] in ops:
                return i
    raise ValueError("expr")


def detalle(expr=None):
    t = _trocear(expr)
    original, lista = list(t), []
    _limpiar(t)
    while len(t) > 1:
        a, b, dentro = 0, len(t), ")" in t
        if dentro:
            b = t.index(")")
            a = max(i for i in range(b) if t[i] == "(") + 1
        p = _siguiente(t, a, b)
        if not (_es_num(t[p - 1]) and _es_num(t[p + 1])):
            raise ValueError("expr")
        x, op, y = t[p - 1], t[p], t[p + 1]
        r = _operar(x, op, y)
        t[p - 1:p + 2] = [r]
        _limpiar(t)
        lista.append({"a": x, "op": op, "b": y, "r": r, "parentesis": dentro, "queda": list(t)})
    if not _es_num(t[0]):
        raise ValueError("expr")
    return {"resultado": t[0], "pasos": len(lista), "original": original, "lista": lista}


def calcular(expr=None):
    """Valor de la expresión."""
    return detalle(expr)["resultado"]
