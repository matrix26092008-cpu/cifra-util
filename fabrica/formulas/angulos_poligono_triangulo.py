"""Ángulo que falta en un triángulo o en un polígono de n lados.

  suma de los ángulos interiores  S = (n − 2)·180°   (triángulo: 180°)
  ángulo que falta                x = S − (suma de los n − 1 ángulos conocidos)
  ángulo exterior en ese vértice  180° − x   (solo si x < 180°)
Entrada: lados (entero de 3 a 12) y angulos (lista con los n − 1 ángulos conocidos, en grados, mayores que 0,
menores que 360 y distintos de 180). La misma lógica está en fabrica/calculadoras/angulos_poligono_triangulo/puro.js.
"""
import math

_EPS = 1e-9


def _num(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v):
        raise ValueError(campo)
    return v


def detalle(lados=None, angulos=None):
    n = _num(lados, "lados")
    if n != int(n) or not 3 <= n <= 12:
        raise ValueError("lados")
    n = int(n)
    if not isinstance(angulos, (list, tuple)) or len(angulos) != n - 1:
        raise ValueError("cuantos")
    conocidos = [_num(a, "angulos") for a in angulos]
    for a in conocidos:
        if not _EPS < a < 360 - _EPS or abs(a - 180) < _EPS:
            raise ValueError("angulos")
    suma = (n - 2) * 180
    conocida = math.fsum(conocidos)
    x = suma - conocida
    if not _EPS < x < 360 - _EPS or abs(x - 180) < _EPS:
        raise ValueError("suma")
    return {"resultado": x, "angulo_falta": x, "suma": suma, "suma_conocidos": conocida, "triangulos": n - 2,
            "exterior": 180 - x if x < 180 else None}


def calcular(lados=None, angulos=None):
    """Ángulo que falta, en grados."""
    return detalle(lados, angulos)["resultado"]
