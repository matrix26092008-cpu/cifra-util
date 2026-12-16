"""Tests de las páginas de vivienda de Francia (DVF) y EE. UU. (ACS): catálogo, fichas, SEO, cifras y rutas."""
import json
import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "fabrica" / "lib"))
sys.path.insert(0, str(RAIZ / "fabrica" / "estaciones"))
sys.path.insert(0, str(RAIZ / "scripts"))
import idiomas  # noqa: E402
import vivienda_intl as VI  # noqa: E402
from catalogo import catalogo  # noqa: E402

SEO = json.loads((RAIZ / "fabrica" / "config.json").read_text(encoding="utf-8"))["robot"]["seo"]


class TestCatalogoIntl(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.t = VI.temas_intl()

    def test_conteos_y_slugs_unicos(self):
        fr = [t for t in self.t.values() if t["tipo"] == VI.TIPO_FR]
        us = [t for t in self.t.values() if t["tipo"] == VI.TIPO_US]
        self.assertEqual(len(fr), 4641)
        self.assertEqual(len(us), 3139)  # 3.144 condados menos 5 sin estimación
        slugs = [t["slug"] for t in self.t.values()]
        self.assertEqual(len(slugs), len(set(slugs)))
        self.assertEqual(len(set(slugs) & {t["slug"] for t in catalogo().values() if t.get("tipo") not in VI.TIPOS}), 0)

    def test_idioma_y_ruta(self):
        f = next(t for t in self.t.values() if t["tipo"] == VI.TIPO_FR)
        u = next(t for t in self.t.values() if t["tipo"] == VI.TIPO_US)
        self.assertEqual((f["idioma"], f["categoria"]), ("fr", "vivienda"))
        self.assertTrue(idiomas.ruta_publicacion("vivienda", f["slug"], "fr").startswith("sitio/fr/prix-immobilier/"))
        self.assertTrue(idiomas.ruta_publicacion("vivienda", u["slug"], "en-us").startswith("sitio/en-us/home-values/"))
        self.assertEqual(idiomas.ruta_publicacion("vivienda", "x", "es"), "sitio/vivienda/x/index.html")

    def test_solo_con_dato(self):
        self.assertNotIn("viv-us-48301", self.t)  # Loving County, Texas: sin estimación
        for t in self.t.values():
            if t["tipo"] == VI.TIPO_FR:
                self.assertTrue(VI.ficha_fr(t["zona"])["orden_tipos"])
                break


class TestFichas(unittest.TestCase):
    def test_ficha_fr(self):
        f = VI.ficha_fr("01004")
        a = f["tipos"]["appartement"]
        self.assertEqual((a["valor"], a["valor_departamento"], a["dif_departamento_pct"]), (2516, 2689, -6.4))
        self.assertEqual(a["puesto_departamento"], {"valor": 17, "de": 27})
        self.assertEqual(f["tipos"]["maison"]["valor"], 2375)
        self.assertIn(2516.0, VI.cifras_citables(f))
        self.assertIn(6.4, VI.cifras_citables(f))

    def test_ficha_fr_solo_un_tipo(self):
        f = VI.ficha_fr("01007")  # Ambronay: solo maison
        self.assertEqual(f["orden_tipos"], ["maison"])
        self.assertNotIn("maison_vs_appartement_pct", f)

    def test_nombre_con_numero_es_citable(self):
        f = VI.ficha_fr("75115")
        self.assertIn(15.0, VI.cifras_citables(f))

    def test_ficha_us(self):
        f = VI.ficha_us("01001")
        self.assertEqual((f["valor"], f["valor_estado"], f["dif_estado_pct"]), (207200, 209900, -1.3))
        self.assertEqual(f["intervalo_bajo"], 207200 - 7252)
        self.assertEqual(f["puesto_estado"]["de"], 67)
        self.assertIn(90.0, VI.cifras_citables(f))

    def test_sin_inventar_nacional(self):
        for z in ("01001", "06037"):
            self.assertNotIn("valor_pais", VI.ficha_us(z))


class TestSeo(unittest.TestCase):
    def test_longitudes_en_todas_las_paginas(self):
        for t in VI.temas_intl().values():
            f = VI.ficha(t)
            self.assertTrue(SEO["min_titulo"] <= len(VI.titulo_seo(f, SEO)) <= SEO["max_titulo"], t["id"])
            self.assertTrue(SEO["min_descripcion"] <= len(VI.descripcion_seo(f, SEO)) <= SEO["max_descripcion"], t["id"])
            self.assertLessEqual(len(VI.h1(f)), SEO["max_h1"], t["id"])

    def test_h1_pedido(self):
        self.assertEqual(VI.h1(VI.ficha_fr("31555")), "Prix immobilier au m² à Toulouse (Haute-Garonne) — DVF 2025")
        self.assertEqual(VI.h1(VI.ficha_us("01001")), "Median home value in Autauga County, Alabama")


class TestRadar(unittest.TestCase):
    def test_tanda_y_pendientes(self):
        temas = VI.temas_intl()
        c = VI.candidatos_intl(temas, [], tanda=5)
        self.assertEqual(len(c), 10)
        reg = [{"tema": c[0]["id"], "estado": "esperando_redaccion"}, {"tema": c[1]["id"], "estado": "empaquetada"}]
        c2 = VI.candidatos_intl(temas, reg, tanda=5)
        self.assertNotIn(c[1]["id"], [t["id"] for t in c2])
        self.assertEqual(sum(1 for t in c2 if t["tipo"] == VI.TIPO_FR), 4 if c[0]["tipo"] == VI.TIPO_FR else 5)


if __name__ == "__main__":
    unittest.main()
