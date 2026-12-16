import datetime as dt
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "scripts"))
import plan_produccion as P  # noqa: E402
import leer_visitas as L  # noqa: E402


class Plan(unittest.TestCase):
    def setUp(self):
        self.d = Path(tempfile.mkdtemp())
        self.antes = P.DATA
        P.DATA = self.d

    def tearDown(self):
        P.DATA = self.antes

    def test_sin_visitas_toma_la_cola(self):
        self.assertEqual(P.plan(dt.date(2026, 12, 16))["acciones"][0]["tipo"], "cola")

    def test_visitas_de_francia_piden_la_variante_francesa(self):
        (self.d / "visitas.csv").write_text("fecha,url_o_slug,visitas,origen\n"
                                            "2026-12-16,/calculadoras/calculadora-tae-desde-tin/,2,contador\n")
        (self.d / "visitas_paises.csv").write_text("fecha,pais,ruta,visitas\n"
                                                   "2026-12-16,FR,/calculadoras/calculadora-tae-desde-tin/,2\n")
        p = P.plan(dt.date(2026, 12, 16))
        self.assertEqual(p["idiomas"], [{"idioma": "fr", "visitas_7d": 2}])
        self.assertIn({"tipo": "variante", "grupo": "tae_desde_tin", "idioma": "fr",
                       "motivo": "2 visitas en 7 días; hay lectores en fr"}, p["acciones"])

    def test_las_pruebas_de_claude_no_cuentan(self):
        (self.d / "visitas.csv").write_text("fecha,url_o_slug,visitas,origen\n2026-12-15,/calculadoras/,1,contador\n")
        self.assertEqual(P.plan(dt.date(2026, 12, 16))["visitas_7d"], 0)


class Paises(unittest.TestCase):
    def test_filas_paises_valida(self):
        datos = {"paises": {"2026-12-16": {"ES": {"/calculadoras/": 3}, "mal": {"/x/": 1}}, "no-fecha": {}}}
        self.assertEqual(L.filas_paises(datos), [["2026-12-16", "ES", "/calculadoras/", "3"]])
        self.assertEqual(L.filas_paises({"dias": {}}), [])


if __name__ == "__main__":
    unittest.main()
