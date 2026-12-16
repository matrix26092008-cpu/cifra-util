"""Actividad real de las últimas 24 h que alimenta la animación del panel (estado_panel.calcular_actividad)
y la tarjeta «Visitas por país»."""
import datetime as dt
import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
for d in ("scripts", "fabrica/lib", "fabrica"):
    sys.path.insert(0, str(RAIZ / d))

import estado_panel as EP  # noqa: E402

AHORA = dt.datetime(2026, 12, 16, 12, 0, tzinfo=dt.timezone.utc)


def pieza(fecha_qc, cat="calculadoras"):
    return {"fecha": fecha_qc[:10], "fecha_qc": fecha_qc, "categoria": cat, "titulo": "T " + fecha_qc, "slug": "s"}


class Actividad(unittest.TestCase):
    def calc(self, reg=(), pubs=(), aprob=(), man=None, curso=None, esperan=0):
        return EP.calcular_actividad(list(reg), list(pubs), list(aprob), man or {}, curso or {}, esperan, AHORA, "2026-12-16")

    def test_sin_actividad(self):
        a = self.calc()
        self.assertEqual((a["producidas_hoy"], a["producidas_24h"], a["publicadas_hoy"], a["descargas_24h"]), (0, 0, 0, 0))
        self.assertIsNone(a["ultima_actividad"])

    def test_ventana_24h(self):
        a = self.calc(reg=[pieza("2026-12-16T11:00:00Z"), pieza("2026-12-15T13:00:00Z"), pieza("2026-12-15T11:00:00Z", "vivienda")])
        self.assertEqual(a["producidas_24h"], 2)           # la de hace 25 h no cuenta
        self.assertEqual(a["producidas_hoy"], 1)
        self.assertEqual(a["producidas_24h_por_categoria"], {"calculadoras": 2})
        self.assertEqual(a["ultima_actividad"], "2026-12-16T11:00:00Z")

    def test_publicadas_aprobadas_descargas_y_en_curso(self):
        pubs = [{"fecha_publicacion": "2026-12-16"}] * 3 + [{"fecha_publicacion": "2026-12-10"}]
        aprob = [{"fecha": "2026-12-16T09:00:00Z", "decision": "aprobar"}, {"fecha": "2026-12-14T09:00:00Z", "decision": "aprobar"}]
        man = {"a.xls": {"fecha_descarga": "2026-12-16T01:00:00Z"}, "b.xls": {"fecha_descarga": "2026-12-10T01:00:00Z"}}
        a = self.calc(pubs=pubs, aprob=aprob, man=man, curso={"calculadoras_nuevas": 2}, esperan=5)
        self.assertEqual((a["publicadas_hoy"], a["aprobadas_24h"], a["descargas_24h"], a["esperan_ok"]), (3, 1, 1, 5))
        self.assertEqual(a["en_curso"]["calculadoras_nuevas"], 2)

    def test_futuro_no_cuenta_como_ultima_actividad(self):
        a = self.calc(reg=[pieza("2026-12-16T11:00:00Z"), pieza("2026-12-17T11:00:00Z")])
        self.assertEqual(a["ultima_actividad"], "2026-12-16T11:00:00Z")


class VisitasPaises(unittest.TestCase):
    def test_estructura_sin_datos_o_con_ellos(self):
        v = EP.visitas_paises(dt.date(2026, 12, 16))
        self.assertEqual(v["hasta"], "2026-12-16")
        self.assertEqual(v["desde"], "2026-12-10")
        self.assertEqual(v["hay_datos"], v["total_7d"] > 0)
        self.assertEqual(EP.NOMBRES_PAIS["XX"], "Desconocido")


if __name__ == "__main__":
    unittest.main()
