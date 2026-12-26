"""Inecuación de primer grado con la incógnita en los dos miembros: a·x + b  (<, ≤, >, ≥)  c·x + d.

Fuente: currículo oficial de Matemáticas de cada país (p. ej. Comunidad de Madrid, Decreto 65/2022, 4.º de ESO,
«Inecuaciones de primer grado con una variable: representación sobre la recta real»). Método estándar: se agrupa
(a − c)·x  signo  d − b y se divide entre a − c; si a − c < 0 la desigualdad cambia de sentido. Si a = c no queda
incógnita: la solución es toda la recta o ningún número.
signo: "lt" (<), "le" (≤), "gt" (>), "ge" (≥). Cada número es 0 o de valor absoluto entre 1e-6 y 1e6.
Una diferencia ≤ 1e-12 veces el mayor de sus dos términos se toma como 0 (error de redondeo de los decimales).
Salida: «intervalos» = lista de [inicio, fin, incluye_inicio, incluye_fin]; None = infinito.
La misma lógica está en fabrica/calculadoras/inecuacion_primer_grado/puro.js.
"""
import math

SIGNOS = ("lt", "le", "gt", "ge")
GIRO = {"lt": "gt", "le": "ge", "gt": "lt", "ge": "le"}


def _num(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or (v != 0 and not 1e-6 <= abs(v) <= 1e6):
        raise ValueError(campo)
    return v


def _resta(p, q):
    r = p - q
    return 0.0 if abs(r) <= 1e-12 * max(abs(p), abs(q)) else r + 0.0


def detalle(a=None, b=None, c=None, d=None, signo="lt"):
    a, b, c, d = _num(a, "a"), _num(b, "b"), _num(c, "c"), _num(d, "d")
    if signo not in SIGNOS:
        raise ValueError("signo")
    A, B = _resta(a, c), _resta(d, b)          # A·x  signo  B
    x1, invierte, final = None, False, signo
    if A == 0:
        cierto = {"lt": 0 < B, "le": 0 <= B, "gt": 0 > B, "ge": 0 >= B}[signo]
        iv, forma = ([[None, None, False, False]], "reales") if cierto else ([], "vacio")
    else:
        x1 = B / A + 0.0
        invierte = A < 0
        if invierte:
            final = GIRO[signo]
        igual = final in ("le", "ge")
        iv = [[x1, None, igual, False]] if final in ("gt", "ge") else [[None, x1, False, igual]]
        forma = "semirrecta"
    return {"coef": A, "termino": B, "invierte": invierte, "signo_final": final, "x1": x1, "forma": forma,
            "n_intervalos": len(iv), "intervalos": iv}


def calcular(a=None, b=None, c=None, d=None, signo="lt"):
    """Número de intervalos que forman la solución: 0 (ninguna) o 1."""
    return detalle(a, b, c, d, signo)["n_intervalos"]
