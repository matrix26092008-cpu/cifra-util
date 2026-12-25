import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "fabrica"))
import robot_aprobador as R  # noqa: E402

BUENA = {"errores": [], "externos": [], "h1": 1, "title": 55, "desc": "x" * 150, "canonical": True,
         "resultado": "24,2 kg/m²", "esCalc": True, "lang": "es", "jsonld": True, "hayJsonld": True,
         "palabras": 600, "basura": False, "imgSinAlt": 0, "desborde": False}


class Navegador(unittest.TestCase):
    def test_pagina_buena_pasa(self):
        self.assertEqual(R.motivos_navegador(BUENA), [])

    def test_detecta_cada_fallo(self):
        casos = [({"errores": ["js: x is not defined"]}, "js"), ({"h1": 2}, "H1"), ({"desc": ""}, "description"),
                 ({"canonical": False}, "canonical"), ({"externos": ["https://cdn.x/y.js"]}, "otro servidor"),
                 ({"resultado": "—"}, "resultado"), ({"desborde": True}, "móvil"), ({"basura": True}, "texto roto"),
                 ({"palabras": 80}, "pobre"), ({"jsonld": False}, "JSON-LD"), ({"title": 90}, "title")]
        for cambio, texto in casos:
            m = R.motivos_navegador(dict(BUENA, **cambio))
            self.assertTrue(any(texto in x for x in m), (cambio, m))

    def test_sin_datos_del_navegador_no_aprueba(self):
        self.assertTrue(R.motivos_navegador({}))

    def test_fallos_van_a_la_incineradora_y_decisiones_humanas_esperan(self):
        self.assertTrue(R.a_incinerar(["se sale de la pantalla en el móvil (390 px)"]))
        self.assertFalse(R.a_incinerar(["ámbar: la decide el titular"]))
        self.assertFalse(R.a_incinerar(["pensiones: por regla, solo con el OK del titular"]))
        self.assertFalse(R.a_incinerar(["tope diario de 300 aprobaciones automáticas: espera a mañana"]))
        self.assertFalse(R.a_incinerar([]))

    def test_solo_lo_devuelto_por_rehacer_puede_sustituir_a_lo_publicado(self):
        def r(tema, *ev):
            return {"tema": tema, "slug": "s-" + tema, "historial": [{"evento": e, "fecha": f} for e, f in ev]}
        reg = [r("a", ("publicada", "2026-12-20")), r("b", ("publicada", "2026-12-20"), ("rehacer", "2026-12-21")), r("b", ("robot", "2026-12-22")),
               r("c", ("rehacer", "2026-12-21")), r("c", ("publicada", "2026-12-22")), {"tema": "d", "slug": "s-d"}]
        self.assertEqual(R.en_reconstruccion(reg), {("b", "s-b")})

    def test_pensiones_e_impuestos_solo_con_formula_verificada(self):
        # Decisión del titular (19/12/2026): el robot decide también pensiones e IRPF, pero el selector
        # no las produce si su fórmula no está verificada contra BOE/AEAT.
        self.assertEqual(R.CATEGORIAS_MANUALES, set())
        from seleccion import bloqueo
        for cat in ("pensiones", "impuestos"):
            self.assertIn("no está verificada", bloqueo({"categoria": cat, "requiere_formula": "formula_inexistente"}) or "")


if __name__ == "__main__":
    unittest.main()


class TestTextosEnSerie(unittest.TestCase):
    def test_plantilla_detectada_y_texto_propio_no(self):
        import tempfile
        from pathlib import Path
        import robot_aprobador as r
        with tempfile.TemporaryDirectory() as d:
            base = "---\ntema: x\n---\n"
            for i in range(6):
                Path(d, f"serie-{i}.md").write_text(base + (
                    f"La mediana de la ciudad número uno queda en {1000+i} euros por metro cuadrado este año. "
                    f"El departamento entero se sitúa en {900+i} euros por metro cuadrado de media. "
                    f"Estas medianas vienen de ventas reales y no sustituyen a una tasación hecha en persona."), encoding="utf-8")
            Path(d, "propio.md").write_text(base + (
                "El puerto marca el precio de esta villa marinera desde hace siglos y se nota en cada calle. "
                "Las casas de pescadores restauradas se venden más caras que los pisos nuevos del ensanche."), encoding="utf-8")
            s = r.textos_en_serie(Path(d))
            self.assertGreater(s["serie-0"], r.MAX_FRASES_EN_SERIE)
            self.assertEqual(s["propio"], 0.0)


class TestTopeCreciente(unittest.TestCase):
    def test_crece_cada_dia_con_techo(self):
        import robot_aprobador as r
        cfg = {"auto_max_dia": 500, "auto_crecimiento": 1.25, "auto_techo_dia": 5000}
        self.assertEqual(r.tope_de_hoy(cfg, {}, "2026-12-17"), 500)
        self.assertEqual(r.tope_de_hoy(cfg, {"2026-12-16": 800}, "2026-12-17"), 1000)
        self.assertEqual(r.tope_de_hoy(cfg, {"2026-12-16": 4800, "2026-12-17": 10}, "2026-12-17"), 5000)
