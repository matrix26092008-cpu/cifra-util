"""Teorema de Pitágoras: lado que falta de un triángulo rectángulo.

Fuente: Real Decreto 217/2022 (enseñanzas mínimas de la ESO, BOE-A-2022-4975), Matemáticas, sentido espacial:
«Relaciones geométricas como la congruencia, la semejanza y la relación pitagórica en figuras planas y tridimensionales:
identificación y aplicación». El BOE nombra la relación; la expresión es la del teorema:  a² + b² = c²,
con a y b los catetos y c la hipotenusa.
  buscar = "hipotenusa": a, b catetos        → c = √(a² + b²)
  buscar = "cateto":     a cateto, b hipotenusa (b > a) → cateto = √(b² − a²)
"""
import math

_LIMITE = 1e9


def _num(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not (math.isfinite(v) and 0 < v <= _LIMITE):
        raise ValueError(campo)
    return v


def detalle(buscar, a=None, b=None):
    if buscar not in ("hipotenusa", "cateto"):
        raise ValueError("buscar")
    a, b = _num(a, "a"), _num(b, "b")
    if buscar == "hipotenusa":
        c1, c2, hip = a, b, math.sqrt(a * a + b * b)
        lado = hip
    else:
        if not b > a:
            raise ValueError("b")
        c1, hip = a, b
        c2 = math.sqrt(b * b - a * a)
        lado = c2
    return {"lado": lado, "cateto_a": c1, "cateto_b": c2, "hipotenusa": hip,
            "area": c1 * c2 / 2, "perimetro": c1 + c2 + hip}


def calcular(buscar, a=None, b=None):
    """Longitud del lado que se busca (hipotenusa o cateto)."""
    return detalle(buscar, a, b)["lado"]
