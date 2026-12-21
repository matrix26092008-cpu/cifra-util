"""Descomposición en factores primos y número primo.

Fuente: currículo oficial de Matemáticas de cada país (p. ej. Real Decreto 217/2022, ESO, BOE-A-2022-4975, «Factores,
múltiplos y divisores. Factorización en números primos para resolver problemas»). Aritmética elemental con enteros:
  n = p1^e1 · p2^e2 · … · pk^ek (teorema fundamental de la aritmética), hallada por división de prueba entre los primos
  hasta √n; n es primo si n ≥ 2 y no tiene más factor que él mismo.
  Cantidad de divisores = (e1+1)·(e2+1)·…·(ek+1);  suma de divisores = Π (p^(e+1) − 1)/(p − 1).
Se admiten enteros de 1 a 10^12. La misma lógica está en fabrica/calculadoras/factores_primos/puro.js.
"""
import math

_LIMITE = 10 ** 12


def _entero(x):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError("numero")
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError("numero")
    if not math.isfinite(v) or v != int(v) or v < 1 or v > _LIMITE:
        raise ValueError("numero")
    return int(v)


def _factorizar(n):
    f, p = [], 2
    while p * p <= n:
        c = 0
        while n % p == 0:
            n //= p
            c += 1
        if c:
            f.append({"p": p, "e": c})
        p += 1 if p == 2 else 2
    if n > 1:
        f.append({"p": n, "e": 1})
    return f


def _es_primo(n):
    if n < 2:
        return False
    if n < 4:
        return True
    if n % 2 == 0:
        return False
    p = 3
    while p * p <= n:
        if n % p == 0:
            return False
        p += 2
    return True


def detalle(numero):
    n = _entero(numero)
    f = _factorizar(n)
    divisores = [1]
    suma = 1
    cant = 1
    for x in f:
        divisores = [d * x["p"] ** k for d in divisores for k in range(x["e"] + 1)]
        suma *= (x["p"] ** (x["e"] + 1) - 1) // (x["p"] - 1)
        cant *= x["e"] + 1
    divisores.sort()
    ant = n - 1
    while ant >= 2 and not _es_primo(ant):
        ant -= 1
    sig = n + 1
    while not _es_primo(sig):
        sig += 1
    return {"factores": f, "es_primo": _es_primo(n), "cantidad_divisores": cant, "suma_divisores": suma,
            "total_factores": sum(x["e"] for x in f), "distintos": len(f), "divisores": divisores,
            "primo_anterior": ant if ant >= 2 else 0, "primo_siguiente": sig}


def calcular(numero):
    """Cantidad de divisores positivos de n."""
    return detalle(numero)["cantidad_divisores"]
