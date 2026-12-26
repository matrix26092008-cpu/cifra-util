"""Conversión de un número natural entre las bases 2, 8, 10 y 16, con los pasos.

Método posicional: valor = Σ cifra · base^posición (a decimal) y divisiones sucesivas entre la base de destino
(el resto de cada división es una cifra, de derecha a izquierda). Enteros de 0 a 4 294 967 295 (32 bits).
La misma lógica está en fabrica/calculadoras/conversor_bases_numericas/puro.js.
"""
_CIFRAS = "0123456789ABCDEF"
_BASES = (2, 8, 10, 16)
_LIMITE = 2 ** 32 - 1


def _base(x, campo):
    if isinstance(x, bool) or str(x) not in [str(b) for b in _BASES]:
        raise ValueError(campo)
    return int(x)


def _a_base(n, base):
    cifras = ""
    while True:
        cifras = _CIFRAS[n % base] + cifras
        n //= base
        if n == 0:
            return cifras


def detalle(numero=None, origen=None, destino=None):
    origen, destino = _base(origen, "origen"), _base(destino, "destino")
    if not isinstance(numero, str):
        raise ValueError("numero")
    t = numero.replace(" ", "").upper()
    if not t or len(t) > 40 or any(c not in _CIFRAS[:origen] for c in t):
        raise ValueError("numero")
    t = t.lstrip("0") or "0"
    n = 0
    for c in t:
        n = n * origen + _CIFRAS.index(c)
    if n > _LIMITE:
        raise ValueError("numero")
    terminos = []
    for i, c in enumerate(t):
        p = len(t) - 1 - i
        v = _CIFRAS.index(c)
        terminos.append({"cifra": c, "valor": v, "exponente": p, "producto": v * origen ** p})
    divisiones = []
    q = n
    while destino != 10:
        divisiones.append({"dividendo": q, "cociente": q // destino, "resto": q % destino, "cifra": _CIFRAS[q % destino]})
        q //= destino
        if q == 0:
            break
    return {"decimal": n, "binario": _a_base(n, 2), "octal": _a_base(n, 8), "hexadecimal": _a_base(n, 16),
            "resultado": _a_base(n, destino), "entrada_normalizada": t, "origen": origen, "destino": destino,
            "terminos": terminos, "divisiones": divisiones}


def calcular(numero=None, origen=None, destino=None):
    """Valor en decimal."""
    return detalle(numero, origen, destino)["decimal"]
