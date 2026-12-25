"""Masa molar y composición porcentual en masa a partir de una fórmula química.

formula: símbolos, subíndices, paréntesis o corchetes e hidratos con punto (CuSO4·5H2O; también * o .).
Pesos atómicos: CIAAW, «Abridged Standard Atomic Weights 2024» (https://ciaaw.org/abridged-atomic-weights.htm),
tabla extraída de la página oficial el 25/12/2026. Los elementos sin peso atómico estándar se rechazan.
La misma lógica está en .../masa_molar_compuesto/puro.js.
"""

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
_SUB = str.maketrans("₀₁₂₃₄₅₆₇₈₉", "0123456789")
_CIERRA = {")": "(", "]": "["}


def _limpia(formula):
    if not isinstance(formula, str):
        raise ValueError("formula")
    f = "".join(formula.translate(_SUB).split(" "))
    f = f.replace("•", "·").replace("*", "·").replace(".", "·")
    if not f or len(f) > 80:
        raise ValueError("formula")
    return f


def _numero(s, i):
    j = i
    while j < len(s) and s[j] in "0123456789":
        j += 1
    if j == i:
        return 1, i
    n = int(s[i:j])
    if s[i] == "0" or n > 1000:
        raise ValueError("formula")
    return n, j


def _parte(s, cuenta):
    mult, i = _numero(s, 0)
    pila = [({}, None)]
    while i < len(s):
        c = s[i]
        if c in "([":
            pila.append(({}, c))
            i += 1
        elif c in ")]":
            grupo, abre = pila.pop()
            if abre != _CIERRA[c] or not grupo:
                raise ValueError("parentesis")
            n, i = _numero(s, i + 1)
            for el, k in grupo.items():
                pila[-1][0][el] = pila[-1][0].get(el, 0) + k * n
        elif "A" <= c <= "Z":
            j = i + 1
            if j < len(s) and "a" <= s[j] <= "z":
                j += 1
            el = s[i:j]
            if el in SIN_PESO:
                raise ValueError("sin_peso")
            if el not in PESOS:
                raise ValueError("elemento")
            n, i = _numero(s, j)
            pila[-1][0][el] = pila[-1][0].get(el, 0) + n
        else:
            raise ValueError("formula")
    if len(pila) != 1:
        raise ValueError("parentesis")
    if not pila[0][0]:
        raise ValueError("formula")
    for el, k in pila[0][0].items():
        cuenta[el] = cuenta.get(el, 0) + k * mult


def detalle(formula=None):
    cuenta = {}
    for parte in _limpia(formula).split("·"):
        if not parte:
            raise ValueError("formula")
        _parte(parte, cuenta)
    if sum(cuenta.values()) > 100000:
        raise ValueError("formula")
    total = 0.0
    for el, n in cuenta.items():
        total += n * PESOS[el]
    comp = [{"el": el, "n": n, "peso": PESOS[el], "masa": n * PESOS[el], "pct": n * PESOS[el] / total * 100}
            for el, n in cuenta.items()]
    sal = {"resultado": total, "M": total, "atomos": sum(cuenta.values()), "elementos": len(cuenta), "comp": comp}
    for c in comp:
        sal["pct_" + c["el"]] = c["pct"]
    return sal


def calcular(formula=None):
    """Masa molar en g/mol."""
    return detalle(formula)["resultado"]
