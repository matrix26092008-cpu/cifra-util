"""Probabilidad de dos sucesos independientes A y B calculados con la regla de Laplace.

  P(A) = favorables_a / posibles_a ; P(B) = favorables_b / posibles_b   (resultados equiprobables)
  contrario: P(no A) = 1 − P(A)
  intersección (independientes): P(A∩B) = P(A)·P(B)
  unión: P(A∪B) = P(A) + P(B) − P(A∩B)
  ninguno: 1 − P(A∪B) ; solo uno de los dos: P(A∪B) − P(A∩B)
Las salidas van en porcentaje (0–100). «que» elige el número principal: «union» o «interseccion».
La misma lógica está en fabrica/calculadoras/probabilidad_simple_compuesta/puro.js.
"""
import math

MAX_CASOS = 1000000


def _entero(x, nombre, minimo, maximo):
    if isinstance(x, bool) or not isinstance(x, (int, float)) or not math.isfinite(x) or x != int(x):
        raise ValueError(nombre)
    if not minimo <= x <= maximo:
        raise ValueError(nombre)
    return int(x)


def detalle(favorables_a, posibles_a, favorables_b, posibles_b, que="union"):
    if que not in ("union", "interseccion"):
        raise ValueError("que")
    na = _entero(posibles_a, "posibles_a", 1, MAX_CASOS)
    fa = _entero(favorables_a, "favorables_a", 0, na)
    nb = _entero(posibles_b, "posibles_b", 1, MAX_CASOS)
    fb = _entero(favorables_b, "favorables_b", 0, nb)
    total = na * nb
    ambos = fa * fb
    solo_a = fa * (nb - fb)
    solo_b = (na - fa) * fb
    ninguno = (na - fa) * (nb - fb)

    def pc(k):
        return 100 * k / total

    union = pc(ambos + solo_a + solo_b)
    inter = pc(ambos)
    return {"resultado": union if que == "union" else inter, "p_a": 100 * fa / na, "p_b": 100 * fb / nb,
            "p_no_a": 100 * (na - fa) / na, "p_no_b": 100 * (nb - fb) / nb, "p_interseccion": inter,
            "p_union": union, "p_solo_a": pc(solo_a), "p_solo_b": pc(solo_b), "p_ninguno": pc(ninguno),
            "p_exactamente_uno": pc(solo_a + solo_b)}


def calcular(favorables_a, posibles_a, favorables_b, posibles_b, que="union"):
    """Probabilidad elegida (unión o intersección), en %."""
    return detalle(favorables_a, posibles_a, favorables_b, posibles_b, que)["resultado"]
