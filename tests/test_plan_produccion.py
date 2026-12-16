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

    def pub(self, filas):
        (self.d / "publicadas.csv").write_text("slug,url,fecha_publicacion\n" + "".join(
            f"{s},https://x{u},2026-12-14\n" for s, u in filas))

    def test_visitas_de_francia_piden_la_variante_francesa(self):
        self.pub([("calculadora-tae-desde-tin", "/calculadoras/calculadora-tae-desde-tin/")])
        (self.d / "visitas.csv").write_text("fecha,url_o_slug,visitas,origen\n"
                                            "2026-12-16,/calculadoras/calculadora-tae-desde-tin/,2,contador\n")
        (self.d / "visitas_paises.csv").write_text("fecha,pais,ruta,visitas\n"
                                                   "2026-12-16,FR,/calculadoras/calculadora-tae-desde-tin/,2\n")
        p = P.plan(dt.date(2026, 12, 16))
        self.assertEqual([i["idioma"] for i in p["idiomas"]], ["fr"])
        self.assertIn(("variante", "tae_desde_tin", "fr"), [(a["tipo"], a.get("grupo"), a.get("idioma")) for a in p["acciones"]])

    def test_reparto_proporcional_a_visitas_por_pagina_no_a_totales(self):
        # 30 páginas de IMC... no: usamos dos estilos reales: 1 página de TAE con 6 visitas frente a 5 de hipoteca con 10
        self.pub([("calculadora-tae-desde-tin", "/calculadoras/calculadora-tae-desde-tin/")] +
                 [(f"h{i}", f"/calculadoras/h{i}/") for i in range(5)])
        filas = "".join(f"2026-12-16,/calculadoras/h{i}/,2,contador\n" for i in range(5))
        (self.d / "visitas.csv").write_text("fecha,url_o_slug,visitas,origen\n"
                                            "2026-12-16,/calculadoras/calculadora-tae-desde-tin/,6,contador\n" + filas)
        p = P.plan(dt.date(2026, 12, 16))
        rep = {e["estilo"]: e for e in p["estilos"]}
        self.assertGreater(rep["calc:tae_desde_tin"]["reparto_pct"], rep["otro"]["reparto_pct"])
        self.assertEqual(p["estilos"][0]["estilo"], "calc:tae_desde_tin")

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
