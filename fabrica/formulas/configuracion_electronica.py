"""Configuración electrónica del estado fundamental de un átomo neutro, por número atómico (1 a 108).

Datos: NIST Atomic Spectra Database (ver. 5.12), tabla «Ionization Energies», columna «Ground Shells»
(https://physics.nist.gov/asd, DOI 10.18434/T4W30F), leída el 26/12/2026. Las cadenas se copian tal cual, con las
abreviaturas [Ne], [Ar], [Kr], [Cd], [Xe], [Hg] y [Rn] que define la nota (a) de la propia tabla. Solo se calcula lo que
NIST tabula. «excepcion» = 1 si el reparto difiere del que daría llenar en el orden de Madelung (diagrama de Moeller).
La misma lógica está en fabrica/calculadoras/configuracion_electronica/puro.js.
"""
import math

SIMBOLOS = (
    "H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br "
    "Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er "
    "Tm Yb Lu Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn Fr Ra Ac Th Pa U Np Pu Am Cm Bk Cf Es Fm Md "
    "No Lr Rf Db Sg Bh Hs"
).split()
NIST = (
    "1s 1s2 1s2.2s 1s2.2s2 1s2.2s2.2p 1s2.2s2.2p2 1s2.2s2.2p3 1s2.2s2.2p4 1s2.2s2.2p5 1s2.2s2.2p6 "
    "[Ne].3s [Ne].3s2 [Ne].3s2.3p [Ne].3s2.3p2 [Ne].3s2.3p3 [Ne].3s2.3p4 [Ne].3s2.3p5 [Ne].3s2.3p6 "
    "[Ar].4s [Ar].4s2 [Ar].3d.4s2 [Ar].3d2.4s2 [Ar].3d3.4s2 [Ar].3d5.4s [Ar].3d5.4s2 [Ar].3d6.4s2 "
    "[Ar].3d7.4s2 [Ar].3d8.4s2 [Ar].3d10.4s [Ar].3d10.4s2 [Ar].3d10.4s2.4p [Ar].3d10.4s2.4p2 "
    "[Ar].3d10.4s2.4p3 [Ar].3d10.4s2.4p4 [Ar].3d10.4s2.4p5 [Ar].3d10.4s2.4p6 [Kr].5s [Kr].5s2 "
    "[Kr].4d.5s2 [Kr].4d2.5s2 [Kr].4d4.5s [Kr].4d5.5s [Kr].4d5.5s2 [Kr].4d7.5s [Kr].4d8.5s [Kr].4d10 "
    "[Kr].4d10.5s [Kr].4d10.5s2 [Cd].5p [Cd].5p2 [Cd].5p3 [Cd].5p4 [Cd].5p5 [Cd].5p6 [Xe].6s [Xe].6s2 "
    "[Xe].5d.6s2 [Xe].4f.5d.6s2 [Xe].4f3.6s2 [Xe].4f4.6s2 [Xe].4f5.6s2 [Xe].4f6.6s2 [Xe].4f7.6s2 "
    "[Xe].4f7.5d.6s2 [Xe].4f9.6s2 [Xe].4f10.6s2 [Xe].4f11.6s2 [Xe].4f12.6s2 [Xe].4f13.6s2 "
    "[Xe].4f14.6s2 [Xe].4f14.5d.6s2 [Xe].4f14.5d2.6s2 [Xe].4f14.5d3.6s2 [Xe].4f14.5d4.6s2 "
    "[Xe].4f14.5d5.6s2 [Xe].4f14.5d6.6s2 [Xe].4f14.5d7.6s2 [Xe].4f14.5d9.6s [Xe].4f14.5d10.6s "
    "[Xe].4f14.5d10.6s2 [Hg].6p [Hg].6p2 [Hg].6p3 [Hg].6p4 [Hg].6p5 [Hg].6p6 [Rn].7s [Rn].7s2 "
    "[Rn].6d.7s2 [Rn].6d2.7s2 [Rn].5f2.6d.7s2 [Rn].5f3.6d.7s2 [Rn].5f4.6d.7s2 [Rn].5f6.7s2 "
    "[Rn].5f7.7s2 [Rn].5f7.6d.7s2 [Rn].5f9.7s2 [Rn].5f10.7s2 [Rn].5f11.7s2 [Rn].5f12.7s2 "
    "[Rn].5f13.7s2 [Rn].5f14.7s2 [Rn].5f14.7s2.7p [Rn].5f14.6d2.7s2 [Rn].5f14.6d3.7s2 "
    "[Rn].5f14.6d4.7s2 [Rn].5f14.6d5.7s2 [Rn].5f14.6d6.7s2"
).split()
NUCLEOS = {
    "Ne": "1s2.2s2.2p6", "Ar": "[Ne].3s2.3p6", "Kr": "[Ar].3d10.4s2.4p6", "Cd": "[Kr].4d10.5s2",
    "Xe": "[Cd].5p6", "Hg": "[Xe].4f14.5d10.6s2", "Rn": "[Hg].6p6",
}
GASES = ((86, "Rn"), (54, "Xe"), (36, "Kr"), (18, "Ar"), (10, "Ne"), (2, "He"))
LETRAS = "spdf"


def _expandir(texto):
    subs = {}
    for t in texto.split("."):
        if t.startswith("["):
            subs.update(_expandir(NUCLEOS[t[1:-1]]))
        else:
            subs[t[:2]] = int(t[2:] or 1)
    return subs


def _clave(s):
    return int(s[0]), LETRAS.index(s[1])


def _madelung(z):
    orden = sorted(((n, l) for n in range(1, 8) for l in range(min(n, 4))), key=lambda x: (x[0] + x[1], x[0]))
    subs = {}
    for n, l in orden:
        if z <= 0:
            break
        subs[str(n) + LETRAS[l]] = min(z, 4 * l + 2)
        z -= subs[str(n) + LETRAS[l]]
    return subs


def _texto(subs, z):
    nucleo, gas = 0, ""
    for g, s in GASES:
        if g < z:
            nucleo, gas = g, s
            break
    dentro = _madelung(nucleo)
    partes = [s + str(subs[s]) for s in sorted(subs, key=_clave) if s not in dentro]
    return " ".join((["[" + gas + "]"] if gas else []) + partes)


def detalle(z=None):
    if isinstance(z, bool):
        raise ValueError("z")
    try:
        v = float(z)
    except (TypeError, ValueError):
        raise ValueError("z")
    if not math.isfinite(v) or v != int(v) or v < 1 or v > 118:
        raise ValueError("z")
    z = int(v)
    if z > len(NIST):
        raise ValueError("sin_dato")
    subs = _expandir(NIST[z - 1])
    capas = [0] * 7
    for s, k in subs.items():
        capas[int(s[0]) - 1] += k
    n_capas = max(int(s[0]) for s in subs)
    regla = _madelung(z)
    sal = {"resultado": capas[n_capas - 1], "z": z, "simbolo": SIMBOLOS[z - 1], "electrones": sum(capas),
           "n_capas": n_capas, "externa": capas[n_capas - 1], "excepcion": 0 if subs == regla else 1,
           "abreviada": _texto(subs, z), "regla": _texto(regla, z),
           "completa": " ".join(s + str(subs[s]) for s in sorted(subs, key=_clave)), "capas": capas[:n_capas]}
    for i in range(7):
        sal["capa_%d" % (i + 1)] = capas[i]
    return sal


def calcular(z=None):
    """Electrones de la capa más externa (mayor número cuántico principal)."""
    return detalle(z)["resultado"]
