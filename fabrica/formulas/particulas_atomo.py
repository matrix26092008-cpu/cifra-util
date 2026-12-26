"""Protones, neutrones y electrones de un isótopo o de un ion monoatómico.

protones = Z; neutrones = A − Z; electrones = Z − carga. No comprueba que el isótopo o el ion existan.
Límites de la calculadora: Z de 1 a 118, A de Z a 300, carga de −10 a +Z (todos enteros).
Símbolos (Z hasta 108): tabla «Ionization Energies» de NIST ASD (DOI 10.18434/T4W30F).
La misma lógica está en fabrica/calculadoras/particulas_atomo/puro.js.
"""
import math

SIMBOLOS = (
    "H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br "
    "Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er "
    "Tm Yb Lu Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn Fr Ra Ac Th Pa U Np Pu Am Cm Bk Cf Es Fm Md "
    "No Lr Rf Db Sg Bh Hs"
).split()


def _entero(x, campo, minimo, maximo):
    if isinstance(x, bool):
        raise ValueError(campo)
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(v) or v != int(v) or v < minimo or v > maximo:
        raise ValueError(campo)
    return int(v)


def detalle(z=None, a=None, q=0):
    z = _entero(z, "z", 1, 118)
    a = _entero(a, "a", z, 300)
    q = 0 if q is None or (isinstance(q, str) and not q.strip()) else _entero(q, "q", -10, z)
    return {"resultado": a - z, "protones": z, "neutrones": a - z, "electrones": z - q, "carga": q, "masico": a,
            "nucleones": a, "simbolo": SIMBOLOS[z - 1] if z <= len(SIMBOLOS) else ""}


def calcular(z=None, a=None, q=0):
    """Número de neutrones."""
    return detalle(z, a, q)["resultado"]
