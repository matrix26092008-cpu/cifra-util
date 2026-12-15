import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "fabrica" / "lib"))
import rendimiento  # noqa: E402


def temas():
    t = {}
    for i in range(5):
        t[f"m{i}"] = {"id": f"m{i}", "tipo": "vivienda_municipio", "categoria": "vivienda", "slug": f"mun-{i}"}
        t[f"p{i}"] = {"id": f"p{i}", "tipo": "vivienda_provincia", "categoria": "vivienda", "slug": f"pro-{i}"}
    return t


class Rendimiento(unittest.TestCase):
    def test_sin_visitas_no_hay_ganador(self):
        r = rendimiento.calcular(temas(), {f"mun-{i}" for i in range(5)}, {})
        self.assertEqual(r["ganadores"], [])
        self.assertEqual(rendimiento.factores(r), {})

    def test_tipo_con_mas_visitas_por_pagina_gana_y_sube_prioridad(self):
        pub = {f"mun-{i}" for i in range(5)} | {f"pro-{i}" for i in range(5)}
        vis = {**{f"mun-{i}": 30 for i in range(5)}, **{f"pro-{i}": 2 for i in range(5)}}
        r = rendimiento.calcular(temas(), pub, vis)
        self.assertEqual(r["ganadores"], ["vivienda_municipio"])
        f = rendimiento.factores(r)["vivienda_municipio"]
        self.assertAlmostEqual(f, round(30 / 16, 2))
        self.assertIn("funciona mejor", r["resumen"])

    def test_pocas_visitas_no_basta(self):
        pub = {f"mun-{i}" for i in range(5)} | {f"pro-{i}" for i in range(5)}
        r = rendimiento.calcular(temas(), pub, {"mun-0": 5})
        self.assertEqual(r["ganadores"], [])


class Tendencia(unittest.TestCase):
    def test_lo_que_gusta_sube_y_lo_que_no_baja(self):
        pub = {f"mun-{i}" for i in range(5)} | {f"pro-{i}" for i in range(5)}
        vis = {**{f"mun-{i}": 30 for i in range(5)}, **{f"pro-{i}": 2 for i in range(5)}}
        f = rendimiento.factores(rendimiento.calcular(temas(), pub, vis))
        self.assertGreater(f["vivienda_municipio"], 1)
        self.assertLess(f["vivienda_provincia"], 1)

    def test_tendencia_creciente_aumenta_el_factor(self):
        pub = {f"mun-{i}" for i in range(5)} | {f"pro-{i}" for i in range(5)}
        vis = {f"mun-{i}": 10 for i in range(5)} | {f"pro-{i}": 10 for i in range(5)}
        # provincias: 10 visitas cada una, todas en los últimos 14 días; municipios: todas hace 20 días
        serie = {**{f"pro-{i}": {"2026-12-10": 10} for i in range(5)}, **{f"mun-{i}": {"2026-11-25": 10} for i in range(5)}}
        r = rendimiento.calcular(temas(), pub, vis, serie_por_slug=serie, hoy="2026-12-15")
        f = rendimiento.factores(r)
        self.assertEqual(f["vivienda_provincia"], 2.0)
        self.assertEqual(f["vivienda_municipio"], 0.5)
        self.assertIn("vivienda_municipio", r["a_la_baja"])


if __name__ == "__main__":
    unittest.main()
