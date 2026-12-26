"""Valor esperado, varianza y desviación típica de una variable aleatoria discreta.

  E(X) = Σ x·p;  Var(X) = Σ (x − E(X))²·p;  σ = raíz de la varianza
Listas de 1 a 100 valores y probabilidades (0 a 1) de igual longitud, con suma 1 (tolerancia 1e-6).
La misma lógica está en fabrica/calculadoras/esperanza_matematica/puro.js.
"""
import math


def _lista(a, campo, maximo):
    if not isinstance(a, list) or not 1 <= len(a) <= 100:
        raise ValueError(campo)
    for x in a:
        if isinstance(x, bool) or not isinstance(x, (int, float)) or not math.isfinite(x) or abs(x) > maximo:
            raise ValueError(campo)
    return a


def detalle(valores=None, probabilidades=None):
    x = _lista(valores, "valores", 1e9)
    p = _lista(probabilidades, "probabilidades", 1)
    if min(p) < 0:
        raise ValueError("probabilidades")
    if len(x) != len(p):
        raise ValueError("longitud")
    total = math.fsum(p)
    if abs(total - 1) > 1e-6:
        raise ValueError("suma")
    xp = [a * b for a, b in zip(x, p)]
    mu = math.fsum(xp)
    q = [(a - mu) * (a - mu) * b for a, b in zip(x, p)]
    v = math.fsum(q)
    return {"resultado": mu, "esperanza": mu, "varianza": v, "desviacion": math.sqrt(v),
            "esperanza_cuadrado": math.fsum(a * a * b for a, b in zip(x, p)), "suma_probabilidades": total,
            "n": len(x), "productos": xp, "terminos_varianza": q}


def calcular(valores=None, probabilidades=None):
    """E(X)."""
    return detalle(valores, probabilidades)["resultado"]
