"""Reparto de gastos compartidos a partes iguales: cuánto le toca a cada uno, saldo de cada persona y quién paga a quién.

Fuente: Código Civil (BOE-A-1889-4763, https://www.boe.es/buscar/act.php?id=BOE-A-1889-4763), artículo 393: «El concurso de los
partícipes, tanto en los beneficios como en las cargas, será proporcional a sus respectivas cuotas. Se presumirán iguales,
mientras no se pruebe lo contrario, las porciones correspondientes a los partícipes en la comunidad.» y artículo 395: todo
copropietario puede obligar a los partícipes a contribuir a los gastos de conservación de la cosa común.
La calculadora aplica la presunción de cuotas iguales (cada uno soporta total / n); no es asesoramiento jurídico.

    total = Σ pagado_i            cuota = total / n            saldo_i = pagado_i − cuota
    (saldo > 0: le deben dinero; saldo < 0: debe dinero)
Liquidación: se empareja al que más debe con el que más se le debe, y así hasta saldar (como mucho n − 1 pagos).
Orden determinista: deudores por saldo ascendente y acreedores por saldo descendente; los empates, por número de persona.
Los saldos menores de medio céntimo se consideran saldados. Máximo 8 personas; la misma lógica está en
fabrica/calculadoras/reparto_gastos_compartidos/puro.js.
"""
EPS = 0.005
LIM = 1e7


def detalle(personas, pagos):
    def num(x):
        return not isinstance(x, bool) and isinstance(x, (int, float)) and x == x
    if not (num(personas) and 2 <= personas <= 8 and personas == int(personas)):
        raise ValueError("personas")
    n = int(personas)
    if not isinstance(pagos, (list, tuple)) or len(pagos) != n:
        raise ValueError("pagos")
    for x in pagos:
        if not (num(x) and 0 <= x <= LIM):
            raise ValueError("pagos")
    total = float(sum(pagos))
    if not total > 0:
        raise ValueError("total")
    cuota = total / n
    saldos = [p - cuota for p in pagos]
    deudores = sorted([[i, -s] for i, s in enumerate(saldos) if s < -EPS], key=lambda x: (-x[1], x[0]))
    acreedores = sorted([[i, s] for i, s in enumerate(saldos) if s > EPS], key=lambda x: (-x[1], x[0]))
    pagos_liq, i, j = [], 0, 0
    while i < len(deudores) and j < len(acreedores):
        m = min(deudores[i][1], acreedores[j][1])
        pagos_liq.append({"de": deudores[i][0] + 1, "a": acreedores[j][0] + 1, "importe": m})
        deudores[i][1] -= m
        acreedores[j][1] -= m
        if deudores[i][1] <= EPS:
            i += 1
        if acreedores[j][1] <= EPS:
            j += 1
    return {"total": total, "cuota": cuota,
            "personas": [{"persona": k + 1, "pagado": pagos[k], "saldo": saldos[k]} for k in range(n)],
            "transferencias": pagos_liq, "n_transferencias": len(pagos_liq),
            "importe_transferido": float(sum(t["importe"] for t in pagos_liq)),
            "mayor_saldo": max(saldos)}


def calcular(personas, pagos):
    """Lo que le toca pagar a cada persona (€): total / n."""
    return detalle(personas, pagos)["cuota"]
