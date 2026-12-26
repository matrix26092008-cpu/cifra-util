"""Raíces racionales y factorización sobre los racionales de un polinomio de grado 3 o 4 con coeficientes enteros.

p: coeficientes del término de mayor grado al independiente, separados por espacios o «;» (enteros entre −1000 y 1000,
el primero distinto de 0). Se saca el factor común (con el signo del coeficiente principal), se prueban las candidatas
r/q (r divide al término independiente, q al principal) dividiendo por (q·x − r) y, si queda un cuarto grado sin raíces
racionales, se busca su descomposición en dos factores de segundo grado con coeficientes enteros.
La misma lógica está en fabrica/calculadoras/raices_polinomio/puro.js.
"""
import math
import re

_ENT = re.compile(r"[+-]?\d{1,4}")


def _coefs(texto):
    if not isinstance(texto, str):
        raise ValueError("p")
    trozos = [t for t in re.split(r"[ \t\r\n;]+|,(?=[ \t\r\n;]|$)", texto.replace("\u2212", "-")) if t]
    if len(trozos) not in (4, 5) or not all(_ENT.fullmatch(t) for t in trozos):
        raise ValueError("p")
    c = [int(t) for t in trozos]
    if any(abs(v) > 1000 for v in c):
        raise ValueError("p")
    if c[0] == 0:
        raise ValueError("cero")
    return c


def _divisores(n):
    n = abs(n)
    return [d for d in range(1, n + 1) if n % d == 0]


def _candidatas(c):
    """Fracciones r/q irreducibles posibles, ordenadas por valor. c[-1] != 0."""
    s = [(e * r, q) for q in _divisores(c[0]) for r in _divisores(c[-1]) for e in (-1, 1) if math.gcd(r, q) == 1]
    return sorted(s, key=lambda f: f[0] / f[1])


def _dividir(c, r, q):
    """Divide entre (q·x − r); devuelve el cociente entero o None si no es exacta."""
    coc, arrastre = [], 0
    for v in c[:-1]:
        t = v + arrastre
        if t % q:
            return None
        coc.append(t // q)
        arrastre = r * (t // q)
    return coc if c[-1] + arrastre == 0 else None


def _dos_cuadraticos(c):
    A, B, C, D, E = c
    for d in _divisores(A):
        g = A // d
        for m in _divisores(E):
            for f in (-m, m):
                i = E // f
                det = g * f - d * i
                pares = []
                if det:
                    ne, nh = B * f - d * D, g * D - i * B
                    if ne % det == 0 and nh % det == 0:
                        pares.append((ne // det, nh // det))
                else:
                    disc = B * B - 4 * g * d * (C - d * i - f * g)
                    if disc >= 0 and math.isqrt(disc) ** 2 == disc:
                        for s in (-math.isqrt(disc), math.isqrt(disc)):
                            if (B + s) % (2 * g) == 0:
                                e = (B + s) // (2 * g)
                                if (B - g * e) % d == 0:
                                    pares.append((e, (B - g * e) // d))
                for e, h in pares:
                    if d * h + e * g == B and d * i + e * h + f * g == C and e * i + f * h == D:
                        return [[d, e, f], [g, h, i]]
    return None


def detalle(p=None):
    c = _coefs(p)
    original = list(c)
    k = math.gcd(*c) * (1 if c[0] > 0 else -1)
    c = [v // k for v in c]
    raices, lineales = [], []
    while len(c) > 1 and c[-1] == 0:
        c = c[:-1]
        raices.append((0, 1))
        lineales.append([1, 0])
    candidatas = _candidatas(c) if len(c) > 1 else []
    for r, q in candidatas:
        while len(c) > 1:
            coc = _dividir(c, r, q)
            if coc is None:
                break
            c = coc
            raices.append((r, q))
            lineales.append([q, -r])
    otros = []
    if len(c) > 1:
        partes = _dos_cuadraticos(c) if len(c) == 5 else None
        otros = sorted(partes) if partes else [c]
    lineales.sort(key=lambda f: -f[1] / f[0])
    factores = []
    for f in lineales + otros:
        if factores and factores[-1][0] == f:
            factores[-1][1] += 1
        else:
            factores.append([f, 1])
    reales = []
    for f in otros:
        if len(f) == 3:
            disc = f[1] * f[1] - 4 * f[0] * f[2]
            if disc > 0:
                reales += [(-f[1] - math.sqrt(disc)) / (2 * f[0]), (-f[1] + math.sqrt(disc)) / (2 * f[0])]
    raices.sort(key=lambda f: f[0] / f[1])
    distintas = []
    for f in raices:
        if f not in distintas:
            distintas.append(f)
    sal = {"resultado": len(raices), "n_racionales": len(raices), "n_distintas": len(distintas),
           "contenido": k, "grado_resto": sum(len(f) - 1 for f in otros), "n_factores": len(lineales) + len(otros),
           "coeficientes": original, "raices": [[r, q] for r, q in distintas],
           "factores": factores, "candidatas": [[r, q] for r, q in candidatas], "irracionales": sorted(reales)}
    for n in range(4):
        sal["raiz%d" % (n + 1)] = raices[n][0] / raices[n][1] if n < len(raices) else None
    return sal


def calcular(p=None):
    """Número de raíces racionales, contando multiplicidad."""
    return detalle(p)["resultado"]
