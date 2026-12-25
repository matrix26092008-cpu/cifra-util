"""Sistema de tres ecuaciones lineales con tres incógnitas.

  a_i·x + b_i·y + c_i·z = d_i  (i = 1, 2, 3)
  Gauss-Jordan con fracciones exactas. Rango de A = rango ampliado = 3: solución única;
  rangos distintos: sin solución; rangos iguales y menores que 3: infinitas soluciones.
Coeficientes: 0, o de valor absoluto entre 10⁻⁹ y 10⁹, tomados tal como se escriben.
La misma lógica está en fabrica/calculadoras/sistema_ecuaciones_3x3/puro.js.
"""
import math
from fractions import Fraction

CAMPOS = ["a1", "b1", "c1", "d1", "a2", "b2", "c2", "d2", "a3", "b3", "c3", "d3"]


def _num(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not (math.isfinite(v) and (v == 0 or 1e-9 <= abs(v) <= 1e9)):
        raise ValueError(campo)
    return Fraction(repr(v))


def _det3(m):
    return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
            - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
            + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))


def detalle(**e):
    v = [_num(e.get(k), k) for k in CAMPOS]
    m = [v[0:4], v[4:8], v[8:12]]
    A = [f[:3] for f in m]
    det = _det3(A)
    dets = [_det3([[f[3] if j == col else f[j] for j in range(3)] for f in m]) for col in range(3)]
    R = [f[:] for f in m]
    pivotes, r = [], 0
    for col in range(3):
        p = next((i for i in range(r, 3) if R[i][col] != 0), None)
        if p is None:
            continue
        R[r], R[p] = R[p], R[r]
        piv = R[r][col]
        R[r] = [x / piv for x in R[r]]
        for i in range(3):
            if i != r and R[i][col] != 0:
                f = R[i][col]
                R[i] = [a - f * b for a, b in zip(R[i], R[r])]
        pivotes.append(col)
        r += 1
    rango = r
    ampliado = rango + (1 if any(R[i][3] != 0 for i in range(rango, 3)) else 0)
    if ampliado > rango:  # normaliza la fila incompatible a 0 = 1
        i = next(i for i in range(rango, 3) if R[i][3] != 0)
        R[rango], R[i] = R[i], R[rango]
        R[rango] = [Fraction(0)] * 3 + [Fraction(1)]
        for k in range(3):
            if k != rango:
                R[k] = R[k][:3] + [Fraction(0)]
    libres = [j for j in range(3) if j not in pivotes]
    x = y = z = None
    param = None
    if ampliado > rango:
        tipo = "sin_solucion"
    elif rango == 3:
        tipo = "unica"
        x, y, z = (float(R[i][3]) for i in range(3))
    else:
        tipo = "infinitas"
        param = []
        for j in range(3):
            if j in libres:
                param.append([0.0, [1.0 if k == j else 0.0 for k in libres]])
            else:
                i = pivotes.index(j)
                param.append([float(R[i][3]), [float(-R[i][k]) for k in libres]])
    return {"resultado": float(det), "tipo": tipo, "x": x, "y": y, "z": z, "det": float(det),
            "det_x": float(dets[0]), "det_y": float(dets[1]), "det_z": float(dets[2]),
            "rango": rango, "rango_ampliado": ampliado, "libres": len(libres) if tipo == "infinitas" else 0,
            "param": param, "reducida": [[float(q) for q in f] for f in R]}


def calcular(**e):
    """Determinante de la matriz de coeficientes."""
    return detalle(**e)["resultado"]
