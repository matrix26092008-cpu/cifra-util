"""Entalpía de reacción: a partir de entalpías de formación (ley de Hess) o de energías de enlace.
Los valores los escribe el usuario. formación: ΔH = Σ n·ΔfH(productos) − Σ n·ΔfH(reactivos);
enlaces: ΔH = Σ n·E(rotos) − Σ n·E(formados). Coeficiente vacío o 0 = fila sin usar."""
import math

FILAS = {"f": (("r1", "r2", "r3"), ("p1", "p2", "p3"), "h"),
         "e": (("b1", "b2", "b3", "b4"), ("f1", "f2", "f3", "f4"), "e")}


def _num(x):
    if isinstance(x, bool):
        return None
    try:
        v = float(x)
    except (TypeError, ValueError):
        return None
    return v if math.isfinite(v) else None


def detalle(**e):
    modo = e.get("modo", "f")
    if modo not in FILAS:
        raise ValueError("modo")
    lado_a, lado_b, suf = FILAS[modo]
    sumas = []
    for lado in (lado_a, lado_b):
        total, usadas = 0.0, 0
        for f in lado:
            cn = e.get(f + "n")
            if cn is None or cn == "":
                continue
            n = _num(cn)
            if n is None or n < 0 or n > 1e6:
                raise ValueError("coef")
            if n == 0:
                continue
            v = _num(e.get(f + suf))
            if v is None or abs(v) > 1e7 or (modo == "e" and v <= 0):
                raise ValueError("entalpia" if modo == "f" else "enlace")
            total += n * v
            usadas += 1
        if not usadas:
            raise ValueError("filas")
        sumas.append(total)
    a, b = sumas
    dh = b - a if modo == "f" else a - b
    if abs(dh) <= 1e-9 * max(abs(a), abs(b)):
        dh = 0.0
    return {"resultado": dh, "dh": dh, "suma_a": a, "suma_b": b, "tipo": 1 if dh < 0 else (2 if dh > 0 else 0)}


def calcular(**e):
    return detalle(**e)["resultado"]
