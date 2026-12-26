"""Campo magnético de una corriente: hilo recto largo, espira (o bobina plana) en su centro y solenoide largo.

modo = h (hilo): B = mu0·I / (2·pi·d), d en cm.
modo = e (espira): B = mu0·N·I / (2·R) en el centro, R en cm, N vueltas.
modo = s (solenoide): B = mu0·mur·N·I / L en el interior, L en cm, N espiras, mur permeabilidad relativa.
mu0 = valor CODATA publicado por el NIST. El resultado principal se da en microteslas.
La misma lógica está en fabrica/calculadoras/campo_magnetico_conductor_solenoide/puro.js.
"""
import math

MU0 = 1.25663706127e-6  # N/A^2


def _num(x, campo):
    if isinstance(x, bool) or x is None or x == "":
        raise ValueError(campo)
    try:
        n = float(x)
    except (TypeError, ValueError):
        raise ValueError(campo)
    if not math.isfinite(n) or n <= 0 or n > 1e9:
        raise ValueError(campo)
    return n


def _vueltas(x):
    n = _num(x, "N")
    if n != int(n):
        raise ValueError("N")
    return int(n)


def detalle(modo="h", i=None, d=None, radio=None, espiras=None, largo=None, mur=1):
    if modo not in ("h", "e", "s"):
        raise ValueError("modo")
    i = _num(i, "i")
    extra = {}
    if modo == "h":
        b = MU0 * i / (2 * math.pi * (_num(d, "d") / 100))
    elif modo == "e":
        try:
            n = _vueltas(espiras)
        except ValueError:
            raise ValueError("espiras")
        b = MU0 * n * i / (2 * (_num(radio, "radio") / 100))
    else:
        try:
            n = _vueltas(espiras)
        except ValueError:
            raise ValueError("espiras")
        largo = _num(largo, "largo") / 100
        mur = _num(mur, "mur")
        extra = {"n": n / largo}
        b = MU0 * mur * n * i / largo
    return {"B_uT": b * 1e6, "B_mT": b * 1e3, "B_T": b, **extra, "resultado": b * 1e6}


def calcular(**entrada):
    """Campo magnético en microteslas."""
    return detalle(**entrada)["resultado"]
