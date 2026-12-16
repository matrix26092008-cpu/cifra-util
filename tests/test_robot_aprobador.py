import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "fabrica"))
import robot_aprobador as R  # noqa: E402

BUENA = {"errores": [], "externos": [], "h1": 1, "title": 55, "desc": "x" * 150, "canonical": True,
         "resultado": "24,2 kg/m²", "esCalc": True}


class Navegador(unittest.TestCase):
    def test_pagina_buena_pasa(self):
        self.assertEqual(R.motivos_navegador(BUENA), [])

    def test_detecta_cada_fallo(self):
        casos = [({"errores": ["js: x is not defined"]}, "js"), ({"h1": 2}, "H1"), ({"desc": ""}, "description"),
                 ({"canonical": False}, "canonical"), ({"externos": ["https://cdn.x/y.js"]}, "otro servidor"),
                 ({"resultado": "—"}, "resultado")]
        for cambio, texto in casos:
            m = R.motivos_navegador(dict(BUENA, **cambio))
            self.assertTrue(any(texto in x for x in m), (cambio, m))

    def test_sin_datos_del_navegador_no_aprueba(self):
        self.assertTrue(R.motivos_navegador({}))

    def test_pensiones_e_impuestos_siempre_manuales(self):
        self.assertEqual(R.CATEGORIAS_MANUALES, {"pensiones", "impuestos"})


if __name__ == "__main__":
    unittest.main()
