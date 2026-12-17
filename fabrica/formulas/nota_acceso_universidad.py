"""Nota de acceso y nota de admisión a la universidad (PAU/EBAU) según el Real Decreto 534/2024.

Fuente: Real Decreto 534/2024, de 11 de junio, por el que se regulan los requisitos de acceso a las enseñanzas universitarias
oficiales de Grado, las características básicas de la prueba de acceso y la normativa básica de los procedimientos de admisión
(BOE-A-2024-11858, texto consolidado abierto y leído el 17/12/2026, estado «Finalizado»):
- art. 14.2: la calificación de la prueba debe ser igual o superior a 4 puntos para tenerse en cuenta;
- art. 15.1: calificación de acceso = 60 % de la nota media de Bachillerato (sin Religión) + 40 % de la calificación de la prueba,
  con tres decimales, redondeada a la milésima más próxima y, en equidistancia, a la superior;
- art. 15.2: se reúnen los requisitos de acceso con una calificación de acceso igual o superior a 5;
- art. 22.3: nota de admisión = calificación de acceso + calificaciones ponderadas de las materias que determine cada universidad,
  seleccionando las más favorables; tres decimales, redondeo a la milésima más próxima y, en equidistancia, a la superior;
- art. 22.4: las universidades públicas dan a conocer cada curso los parámetros de ponderación (los pone el usuario).

    acceso = 0,6 · bachillerato + 0,4 · prueba            (redondeado a 3 decimales, empate hacia arriba)
    admisión = acceso + suma de las k mayores (nota_i · ponderación_i)   (redondeado a 3 decimales, empate hacia arriba)

Todo se calcula en enteros (milésimas) para que el redondeo sea exacto. Admite hasta 3 decimales en notas y ponderaciones y hasta
4 materias (`nota_i`, `pond_i`, vacías si no se usan); `materias_a_sumar` es cuántas de ellas suma la universidad (las más
favorables). La misma lógica está en fabrica/calculadoras/nota_acceso_universidad/puro.js.
"""
from decimal import Decimal, InvalidOperation

NMAT = 4


def _milesimas(v, campo, minimo, maximo):
    """Valor a milésimas enteras; ValueError si no es un número con ≤ 3 decimales dentro del rango."""
    if isinstance(v, bool) or v in ("", None):
        raise ValueError(campo)
    try:
        d = Decimal(str(v).replace(",", ".").strip())
    except InvalidOperation:
        raise ValueError(campo) from None
    if not d.is_finite() or d * 1000 != (d * 1000).to_integral_value() or not minimo <= d <= maximo:
        raise ValueError(campo)
    return int(d * 1000)


def detalle(nota_bachillerato, nota_prueba, materias_a_sumar=2, **materias):
    b = _milesimas(nota_bachillerato, "nota_bachillerato", 0, 10)
    p = _milesimas(nota_prueba, "nota_prueba", 0, 10)
    if isinstance(materias_a_sumar, bool) or materias_a_sumar in ("", None):
        raise ValueError("materias_a_sumar")
    try:
        k = int(Decimal(str(materias_a_sumar)))
        if Decimal(str(materias_a_sumar)) != k:
            raise ValueError
    except (InvalidOperation, ValueError):
        raise ValueError("materias_a_sumar") from None
    if not 1 <= k <= NMAT:
        raise ValueError("materias_a_sumar")
    extra = set(materias) - {f"{c}_{i}" for i in range(1, NMAT + 1) for c in ("nota", "pond")}
    if extra:
        raise TypeError(sorted(extra)[0])
    productos = []  # (producto en millonésimas, número de materia)
    for i in range(1, NMAT + 1):
        n, w = materias.get(f"nota_{i}"), materias.get(f"pond_{i}")
        vn, vw = n in ("", None), w in ("", None)
        if vn and vw:
            continue
        nm = _milesimas(n, f"nota_{i}", 0, 10) if not vn else None
        wm = _milesimas(w, f"pond_{i}", 0, 1) if not vw else None
        if nm is None:
            raise ValueError(f"nota_{i}")
        if wm is None:
            raise ValueError(f"pond_{i}")
        productos.append((nm * wm, i))
    productos.sort(key=lambda t: (-t[0], t[1]))
    usadas = productos[:k]
    acceso = (6 * b + 4 * p + 5) // 10                      # milésimas, empate hacia arriba
    suma = sum(t[0] for t in usadas)                         # millonésimas
    admision = (acceso * 1000 + suma + 500) // 1000          # milésimas, empate hacia arriba
    prueba_valida = int(p >= 4000)
    return {"nota_acceso": acceso / 1000, "nota_admision": admision / 1000,
            "suma_ponderadas": ((suma + 500) // 1000) / 1000,
            "aporte_bachillerato": 6 * b / 10000, "aporte_prueba": 4 * p / 10000,
            "prueba_valida": prueba_valida, "requisitos": int(prueba_valida and acceso >= 5000),
            "materias_usadas": len(usadas),
            "materias": [{"n": i, "producto": prod / 1000000} for prod, i in usadas]}


def calcular(nota_bachillerato, nota_prueba, materias_a_sumar=2, **materias):
    """Nota de admisión (0-10 más las materias ponderadas); el resto va en detalle()."""
    return detalle(nota_bachillerato, nota_prueba, materias_a_sumar, **materias)["nota_admision"]
