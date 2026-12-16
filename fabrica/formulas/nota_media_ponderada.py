"""Media ponderada de calificaciones y nota necesaria en el examen final.

Fuente: Real Decreto 1125/2003, de 5 de septiembre, artículo 5 (BOE-A-2003-17643,
https://www.boe.es/buscar/act.php?id=BOE-A-2003-17643): «La media del expediente académico de cada alumno será el resultado de la
aplicación de la siguiente fórmula: suma de los créditos obtenidos por el alumno multiplicados cada uno de ellos por el valor de las
calificaciones que correspondan, y dividida por el número de créditos totales obtenidos por el alumno» y escala numérica de 0 a 10.
Se generaliza: los créditos son los pesos de cada nota.
    media = Σ(nota·peso) / Σ(peso)
    nota necesaria x en un examen de peso p para llegar a una media objetivo M:  x = (M·(Σpeso + p) − Σ(nota·peso)) / p
"""

NOTA_MAX = 10.0


def _num(x, campo):
    if isinstance(x, bool) or not isinstance(x, (int, float)) or x != x:
        raise ValueError(campo)
    return float(x)


def detalle(modo, notas, pesos, peso_examen=None, objetivo=None):
    if modo not in ("media", "necesaria"):
        raise ValueError("modo")
    if not isinstance(notas, (list, tuple)) or not isinstance(pesos, (list, tuple)) or len(notas) != len(pesos) or not notas:
        raise ValueError("notas")
    ns = [_num(n, "notas") for n in notas]
    ps = [_num(p, "pesos") for p in pesos]
    if any(not 0 <= n <= NOTA_MAX for n in ns):
        raise ValueError("notas")
    if any(not 0 <= p <= 1e6 for p in ps) or sum(ps) <= 0:
        raise ValueError("pesos")
    sp = sum(ps)
    suma = sum(n * p for n, p in zip(ns, ps))
    res = {"media": suma / sp, "suma_pesos": sp, "suma_ponderada": suma}
    if modo == "necesaria":
        pe = _num(peso_examen, "peso_examen")
        ob = _num(objetivo, "objetivo")
        if not 0 < pe <= 1e6:
            raise ValueError("peso_examen")
        if not 0 <= ob <= NOTA_MAX:
            raise ValueError("objetivo")
        x = (ob * (sp + pe) - suma) / pe
        res.update({"necesaria": max(x, 0.0), "necesaria_bruta": x, "alcanzable": x <= NOTA_MAX,
                    "ya_conseguido": x <= 0, "peso_examen": pe, "objetivo": ob})
    return res


def calcular(modo, notas, pesos, peso_examen=None, objetivo=None):
    """Media ponderada (modo «media») o nota necesaria en el examen final (modo «necesaria»)."""
    d = detalle(modo, notas, pesos, peso_examen, objetivo)
    return d["media"] if modo == "media" else d["necesaria"]
