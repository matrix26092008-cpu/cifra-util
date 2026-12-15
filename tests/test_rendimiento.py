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


if __name__ == "__main__":
    unittest.main()
