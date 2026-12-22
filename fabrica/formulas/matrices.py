"""Determinante e inversa de una matriz 2×2 o 3×3.

  2×2: det = a11·a22 − a12·a21
  3×3: desarrollo por adjuntos de la primera fila
  inversa = (matriz de adjuntos traspuesta) / det, solo si det ≠ 0
n = 2 o 3; cada elemento entre −1e6 y 1e6. Un determinante despreciable frente a sus términos se toma como 0
(evita que el redondeo en coma flotante dé por invertible una matriz singular).
La misma lógica está en fabrica/calculadoras/matrices/puro.js.
"""
import math


def _num(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or abs(v) > 1e6:
        raise ValueError(campo)
    return v


def detalle(n=None, **celdas):
    n = _num(n, "n")
    if n not in (2, 3):
        raise ValueError("n")
    n = int(n)
    m = [[_num(celdas.get(f"a{i + 1}{j + 1}"), "celda") for j in range(n)] for i in range(n)]
    if n == 2:
        adj = [[m[1][1], -m[0][1]], [-m[1][0], m[0][0]]]
        terminos = [m[0][0] * m[1][1], -m[0][1] * m[1][0]]
    else:
        def cof(i, j):
            f = [(i + 1) % 3, (i + 2) % 3]
            c = [(j + 1) % 3, (j + 2) % 3]
            return m[f[0]][c[0]] * m[f[1]][c[1]] - m[f[0]][c[1]] * m[f[1]][c[0]]
        adj = [[cof(j, i) for j in range(3)] for i in range(3)]
        terminos = [m[0][j] * adj[j][0] for j in range(3)]
    det = sum(terminos)
    escala = sum(abs(t) for t in terminos)
    if abs(det) <= 1e-12 * escala:
        det = 0.0
    r = {"resultado": det, "det": det, "invertible": 1 if det != 0 else 0}
    if det != 0:
        for i in range(n):
            for j in range(n):
                r[f"i{i + 1}{j + 1}"] = adj[i][j] / det + 0.0
    return r


def calcular(n=None, **celdas):
    """Determinante."""
    return detalle(n, **celdas)["resultado"]
