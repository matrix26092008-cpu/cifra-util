"""Inecuación de primer o segundo grado con una incógnita: a·x² + b·x + c  (<, ≤, >, ≥)  0.

Fuente: currículo oficial de Matemáticas de cada país (p. ej. Comunidad de Madrid, Decreto 65/2022, 4.º de ESO,
«Inecuaciones de primer y segundo grado»). Método estándar (signo del binomio o del trinomio):
  a = 0 (b ≠ 0): la raíz es r = −c/b y la solución es la semirrecta a un lado de r.
  a ≠ 0: D = b² − 4ac. El trinomio tiene el signo de a fuera de las raíces y el contrario entre ellas.
signo: "lt" (<), "le" (≤), "gt" (>), "ge" (≥). Cada coeficiente es 0 o de valor absoluto entre 1e-6 y 1e6.
Un discriminante con |D| ≤ 1e-12·max(b², |4ac|) se toma como 0 (error de redondeo de los decimales).
Salida: «intervalos» = lista de [inicio, fin, incluye_inicio, incluye_fin]; None = infinito. Un punto aislado es [p, p, True, True].
La misma lógica está en fabrica/calculadoras/inecuacion_segundo_grado/puro.js.
"""
import math

SIGNOS = ("lt", "le", "gt", "ge")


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


def detalle(a=None, b=None, c=None, signo="le"):
    a, b, c = _num(a, "a"), _num(b, "b"), _num(c, "c")
    if signo not in SIGNOS:
        raise ValueError("signo")
    positivo = signo in ("gt", "ge")   # se pide que la expresión sea positiva
    igual = signo in ("le", "ge")      # los ceros son solución
    D = x1 = x2 = None
    if a == 0:
        if b == 0:
            raise ValueError("ab")
        grado = 1
        x1 = -c / b + 0.0
        if positivo == (b > 0):
            iv, forma = [[x1, None, igual, False]], "semirrecta"
        else:
            iv, forma = [[None, x1, False, igual]], "semirrecta"
    else:
        grado = 2
        D = b * b - 4 * a * c
        if abs(D) <= 1e-12 * max(b * b, abs(4 * a * c)):
            D = 0.0
        fuera = (a > 0) == positivo    # la solución está donde el trinomio tiene el signo de a
        todo = [[None, None, False, False]]
        if D > 0:
            q = -(b + math.copysign(math.sqrt(D), b)) / 2
            x1, x2 = sorted([q / a + 0.0, c / q + 0.0])
            if fuera:
                iv, forma = [[None, x1, False, igual], [x2, None, igual, False]], "dos_semirrectas"
            else:
                iv, forma = [[x1, x2, igual, igual]], "segmento"
        elif D == 0:
            x1 = x2 = -b / (2 * a) + 0.0
            if fuera and igual:
                iv, forma = todo, "reales"
            elif fuera:
                iv, forma = [[None, x1, False, False], [x1, None, False, False]], "menos_punto"
            elif igual:
                iv, forma = [[x1, x1, True, True]], "punto"
            else:
                iv, forma = [], "vacio"
        else:
            iv, forma = (todo, "reales") if fuera else ([], "vacio")
    return {"grado": grado, "discriminante": D, "x1": x1, "x2": x2, "forma": forma, "n_intervalos": len(iv),
            "intervalos": iv}


def calcular(a=None, b=None, c=None, signo="le"):
    """Número de intervalos (o puntos aislados) que forman la solución: 0, 1 o 2."""
    return detalle(a, b, c, signo)["n_intervalos"]
