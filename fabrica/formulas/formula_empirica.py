"""Fórmula empírica y molecular a partir del porcentaje en masa o de la masa de cada elemento.

moles = cantidad / peso atómico; razón = moles / el menor; se busca el menor multiplicador k (1 a 12) con el que
todas las razones·k quedan a 0,08 o menos de un entero (criterio de redondeo de esta calculadora).
Con la masa molar M del compuesto: n = M / masa de la fórmula empírica (entero, margen 0,1).
um = pct (porcentajes, deben sumar entre 99 y 101) o g (masas en gramos).
Pesos atómicos: CIAAW, «Abridged Standard Atomic Weights 2024»; tabla copiada de formulas/masa_molar_compuesto.py.
La misma lógica está en fabrica/calculadoras/formula_empirica/puro.js.
"""
import math

PESOS = {
    "H": 1.0080, "He": 4.0026, "Li": 6.94, "Be": 9.0122, "B": 10.81, "C": 12.011, "N": 14.007, "O": 15.999, "F":
    18.998, "Ne": 20.180, "Na": 22.990, "Mg": 24.305, "Al": 26.982, "Si": 28.085, "P": 30.974, "S": 32.06, "Cl":
    35.45, "Ar": 39.95, "K": 39.098, "Ca": 40.078, "Sc": 44.956, "Ti": 47.867, "V": 50.942, "Cr": 51.996, "Mn":
    54.938, "Fe": 55.845, "Co": 58.933, "Ni": 58.693, "Cu": 63.546, "Zn": 65.38, "Ga": 69.723, "Ge": 72.630, "As":
    74.922, "Se": 78.971, "Br": 79.904, "Kr": 83.798, "Rb": 85.468, "Sr": 87.62, "Y": 88.906, "Zr": 91.222, "Nb":
    92.906, "Mo": 95.95, "Ru": 101.07, "Rh": 102.91, "Pd": 106.42, "Ag": 107.87, "Cd": 112.41, "In": 114.82, "Sn":
    118.71, "Sb": 121.76, "Te": 127.60, "I": 126.90, "Xe": 131.29, "Cs": 132.91, "Ba": 137.33, "La": 138.91, "Ce":
    140.12, "Pr": 140.91, "Nd": 144.24, "Sm": 150.36, "Eu": 151.96, "Gd": 157.25, "Tb": 158.93, "Dy": 162.50,
    "Ho": 164.93, "Er": 167.26, "Tm": 168.93, "Yb": 173.05, "Lu": 174.97, "Hf": 178.49, "Ta": 180.95, "W": 183.84,
    "Re": 186.21, "Os": 190.23, "Ir": 192.22, "Pt": 195.08, "Au": 196.97, "Hg": 200.59, "Tl": 204.38, "Pb": 207.2,
    "Bi": 208.98, "Th": 232.04, "Pa": 231.04, "U": 238.03,
}
SIN_PESO = {
    "Tc", "Pm", "Po", "At", "Rn", "Fr", "Ra", "Ac", "Np", "Pu", "Am", "Cm", "Bk", "Cf", "Es", "Fm", "Md", "No",
    "Lr", "Rf", "Db", "Sg", "Bh", "Hs", "Mt", "Ds", "Rg", "Cn", "Nh", "Fl", "Mc", "Lv", "Ts", "Og",
}
FILAS = 5
TOL = 0.08
KMAX = 12
_SUBI = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")


def _num(x, campo):
    if isinstance(x, bool):
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or v <= 0 or v > 1e9:
        raise ValueError(campo)
    return v


def _vacio(x):
    return x is None or (isinstance(x, str) and x.strip() == "")


def _texto(subs, factor):
    return "".join(el + (str(s * factor).translate(_SUBI) if s * factor > 1 else "") for el, s in subs)


def detalle(um="pct", M=None, **filas):
    if um not in ("pct", "g"):
        raise ValueError("um")
    comp = []
    for i in range(1, FILAS + 1):
        el, v = filas.get("el%d" % i), filas.get("v%d" % i)
        if _vacio(el) and _vacio(v):
            continue
        if _vacio(el) or _vacio(v):
            raise ValueError("incompleto")
        el = str(el).strip()
        if el in SIN_PESO:
            raise ValueError("sin_peso")
        if el not in PESOS:
            raise ValueError("elemento")
        if any(c["el"] == el for c in comp):
            raise ValueError("repetido")
        v = _num(v, "valor")
        comp.append({"el": el, "v": v, "peso": PESOS[el], "mol": v / PESOS[el]})
    if len(comp) < 2:
        raise ValueError("pocos")
    suma = sum(c["v"] for c in comp)
    if um == "pct" and not 99 - 1e-9 <= suma <= 101 + 1e-9:
        raise ValueError("suma")
    menor = min(c["mol"] for c in comp)
    for c in comp:
        c["razon"] = c["mol"] / menor
        if c["razon"] > 1000:
            raise ValueError("proporcion")
    k = 0
    for j in range(1, KMAX + 1):
        if all(abs(c["razon"] * j - math.floor(c["razon"] * j + 0.5)) <= TOL for c in comp):
            k = j
            break
    if not k:
        raise ValueError("proporcion")
    for c in comp:
        c["sub"] = int(math.floor(c["razon"] * k + 0.5))
    me = sum(c["sub"] * c["peso"] for c in comp)
    subs = [(c["el"], c["sub"]) for c in comp]
    n = 0
    if not _vacio(M):
        M = _num(M, "M")
        q = M / me
        n = int(math.floor(q + 0.5))
        if n < 1 or abs(q - n) > 0.1:
            raise ValueError("M")
    sal = {"resultado": me, "Me": me, "k": k, "suma": suma, "n": n, "comp": comp,
           "empirica": _texto(subs, 1), "molecular": _texto(subs, n) if n else ""}
    for c in comp:
        sal["sub_" + c["el"]] = c["sub"]
    return sal


def calcular(um="pct", M=None, **filas):
    """Masa molar de la fórmula empírica, en g/mol."""
    return detalle(um, M, **filas)["resultado"]
