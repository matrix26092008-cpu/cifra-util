"""Error absoluto, relativo y porcentual de una medida o aproximación.

  modo "valor":          Ea = |aproximado − real|;  Er = Ea/|real|;  porcentual = 100·Er
  modo "incertidumbre":  Ea = incertidumbre de la medida;  Er = Ea/|medida|;  intervalo medida ± Ea
Cada número es 0 o de valor absoluto entre 1e-12 y 1e12.
La misma lógica está en fabrica/calculadoras/error_absoluto_relativo/puro.js.
"""
import math


def _num(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        x = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(x) or (x != 0 and not 1e-12 <= abs(x) <= 1e12):
        raise ValueError(campo)
    return x


def detalle(modo="valor", real=None, aproximado=None, medida=None, incertidumbre=None):
    if modo == "valor":
        v = _num(real, "real")
        if v == 0:
            raise ValueError("real")
        ap = _num(aproximado, "aproximado")
        dif = ap - v
        ea, base = abs(dif), abs(v)
        minimo, maximo = min(v, ap), max(v, ap)
    elif modo == "incertidumbre":
        m = _num(medida, "medida")
        if m == 0:
            raise ValueError("medida")
        ea = _num(incertidumbre, "incertidumbre")
        if ea < 0:
            raise ValueError("incertidumbre")
        dif, base = 0.0, abs(m)
        minimo, maximo = m - ea, m + ea
    else:
        raise ValueError("modo")
    er = ea / base
    return {"resultado": 100 * er, "absoluto": ea, "relativo": er, "diferencia": dif, "minimo": minimo, "maximo": maximo}


def calcular(modo="valor", real=None, aproximado=None, medida=None, incertidumbre=None):
    """Error porcentual."""
    return detalle(modo, real, aproximado, medida, incertidumbre)["resultado"]
