"""Constante de equilibrio Kc y cociente de reacción Q para a A + b B ⇌ c C + d D.

Q = [C]^c·[D]^d / ([A]^a·[B]^b), concentraciones en mol/L. modo «kc»: las concentraciones son las del
equilibrio (todas > 0) y el resultado es Kc. modo «q»: se calcula Q con las concentraciones dadas y se compara
con la Kc introducida (> 0). Coeficientes enteros de 0 a 10 (a y c, al menos 1); la especie con coeficiente 0
no interviene. Sólidos y líquidos puros no entran en la expresión.
La misma lógica está en fabrica/calculadoras/constante_equilibrio/puro.js.
"""
import math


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


def detalle(modo=None, a=None, b=None, c=None, d=None, ca=None, cb=None, cc=None, cd=None, k=None):
    if modo not in ("kc", "q"):
        raise ValueError("modo")
    coef = {}
    for n, x, minimo in (("a", a, 1), ("b", b, 0), ("c", c, 1), ("d", d, 0)):
        v = _num(x, n)
        if v != math.floor(v) or v < minimo or v > 10:
            raise ValueError(n)
        coef[n] = int(v)
    conc = {}
    for n, x in (("a", ca), ("b", cb), ("c", cc), ("d", cd)):
        if coef[n] == 0:
            continue
        v = _num(x, "c" + n)
        if v < 0 or v > 1e6 or (v == 0 and (modo == "kc" or n in "ab")):
            raise ValueError("c" + n)
        conc[n] = v
    num = den = 1.0
    for n, v in conc.items():
        if n in "cd":
            num *= v ** coef[n]
        else:
            den *= v ** coef[n]
    if den == 0 or not math.isfinite(num) or not math.isfinite(den):
        raise ValueError("rango")
    q = num / den
    hay_productos = all(v > 0 for n, v in conc.items() if n in "cd")
    if not math.isfinite(q) or (q == 0 and hay_productos):
        raise ValueError("rango")
    signo = 0
    if modo == "q":
        kv = _num(k, "k")
        if kv <= 0:
            raise ValueError("k")
        # 1: Q < K (avanza hacia productos); -1: Q > K (hacia reactivos); 0: en equilibrio
        signo = 0 if abs(q - kv) <= 1e-9 * kv else (1 if q < kv else -1)
    return {"resultado": q, "cociente": q, "numerador": num, "denominador": den,
            "delta_n": coef["c"] + coef["d"] - coef["a"] - coef["b"], "sentido": signo}


def calcular(modo=None, a=None, b=None, c=None, d=None, ca=None, cb=None, cc=None, cd=None, k=None):
    """Kc (modo kc) o Q (modo q)."""
    return detalle(modo, a, b, c, d, ca, cb, cc, cd, k)["resultado"]
