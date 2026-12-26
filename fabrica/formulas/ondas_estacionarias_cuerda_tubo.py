"""Ondas estacionarias: armónicos de una cuerda fija por los dos extremos, un tubo abierto y un tubo cerrado por un extremo.

tipo = s (cuerda) o a (tubo abierto): f_n = n·v / (2·L), n = 1, 2, 3…
tipo = c (tubo cerrado por un extremo): f_n = n·v / (4·L), solo n impar.
L en metros, v en m/s. Nodos y vientres: de desplazamiento, contando los extremos.
La misma lógica está en fabrica/calculadoras/ondas_estacionarias_cuerda_tubo/puro.js.
"""
import math


def _num(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        n = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(n) or n <= 0 or n > 1e9:
        raise ValueError(campo)
    return n


def detalle(tipo="s", largo=None, v=None, n=1):
    if tipo not in ("s", "a", "c"):
        raise ValueError("tipo")
    largo = _num(largo, "largo")
    v = _num(v, "v")
    n = _num(n, "n")
    if n != int(n) or n > 50:
        raise ValueError("n")
    n = int(n)
    if tipo == "c" and n % 2 == 0:
        raise ValueError("par")
    f1 = v / ((4 if tipo == "c" else 2) * largo)
    f = n * f1
    if tipo == "s":
        nodos, vientres = n + 1, n
    elif tipo == "a":
        nodos, vientres = n, n + 1
    else:
        nodos = vientres = (n + 1) // 2
    return {"f": f, "f1": f1, "lam": v / f, "nodos": nodos, "vientres": vientres, "resultado": f}


def calcular(**entrada):
    """Frecuencia del armónico, en hercios."""
    return detalle(**entrada)["resultado"]
