"""Ecuación con una raíz cuadrada: √(a·x + b) = c·x + d, descartando las soluciones falsas (extrañas).

Fuente: currículos oficiales de Matemáticas (p. ej. California Common Core, A-REI.2: «Solve simple rational and radical
equations in one variable, and give examples showing how extraneous solutions may arise»). Álgebra elemental:
  al elevar al cuadrado: c²x² + (2cd − a)x + (d² − b) = 0;
  una raíz x de esa ecuación solo es solución si c·x + d ≥ 0 (entonces a·x + b = (c·x + d)² ≥ 0).
a, b, c, d: 0 o de 0,001 a 1000 en valor absoluto; a y c no pueden ser 0 a la vez.
La misma lógica está en fabrica/calculadoras/ecuacion_radical/puro.js.
"""
import math


def _num(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or (v != 0 and not 0.001 <= abs(v) <= 1000):
        raise ValueError(campo)
    return v + 0.0


def detalle(a, b, c, d):
    a, b, c, d = _num(a, "a"), _num(b, "b"), _num(c, "c"), _num(d, "d")
    if a == 0 and c == 0:
        raise ValueError("sin_x")
    A, B, C = c * c, 2 * c * d - a, d * d - b
    disc = None
    if c == 0:
        candidatas = [-C / B + 0.0]
    else:
        disc = a * a - 4 * a * c * d + 4 * b * c * c
        if abs(disc) <= 1e-12 * (a * a + abs(4 * a * c * d) + abs(4 * b * c * c)):
            disc = 0.0
        if disc < 0:
            candidatas = []
        elif disc == 0:
            candidatas = [-B / (2 * A) + 0.0]
        else:
            q = -(B + math.copysign(math.sqrt(disc), B)) / 2
            candidatas = sorted([q / A + 0.0, C / q + 0.0])
    lista = []
    for x in candidatas:
        g = c * x + d
        if abs(g) <= 1e-9 * max(abs(c * x), abs(d), 1e-3):
            g = 0.0
        lista.append({"x": x, "radicando": max(a * x + b, 0.0) if g >= 0 else a * x + b, "derecha": g, "valida": g >= 0})
    validas = [p["x"] for p in lista if p["valida"]]
    falsas = [p["x"] for p in lista if not p["valida"]]
    return {"A": A, "B": B, "C": C, "discriminante": disc, "candidatas": lista,
            "n_candidatas": len(lista), "n_soluciones": len(validas), "n_falsas": len(falsas),
            "x1": validas[0] if validas else None, "x2": validas[1] if len(validas) > 1 else None,
            "falsa": falsas[0] if falsas else None}


def calcular(a, b, c, d):
    """Número de soluciones verdaderas de √(ax + b) = cx + d."""
    return detalle(a, b, c, d)["n_soluciones"]
