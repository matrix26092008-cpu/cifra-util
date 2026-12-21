"""Sitio multilingüe: índices por idioma, hreflang recíprocos entre las páginas presentes, sitemap con alternativas y x-default."""
import re
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "fabrica" / "lib"))
sys.path.insert(0, str(RAIZ / "scripts"))
sys.path.insert(0, str(RAIZ / "tests"))

import construir  # noqa: E402
import idiomas  # noqa: E402
import test_calculadoras as TC  # noqa: E402
from catalogo import catalogo  # noqa: E402

TEMAS = catalogo()


class SitioMultilingue(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp())
        cls.viejo = (construir.RAIZ, construir.SITIO)
        construir.RAIZ, construir.SITIO = cls.tmp, cls.tmp / "sitio"
        construir.SITIO.mkdir()
        fichas = []
        red = Path(__file__).resolve().parents[1] / "fabrica" / "redaccion"
        elegidas = [t for t in TEMAS.values() if t.get("grupo") == "hipoteca" and (red / f"{t['slug']}.md").exists()]  # países con texto
        for t in elegidas:
            html, f, meta = TC.pagina_de(t)
            origen = cls.tmp / "orig" / t["slug"] / "index.html"
            origen.parent.mkdir(parents=True)
            origen.write_text(html, encoding="utf-8")
            loc = t.get("idioma", "es")
            fichas.append({"slug": t["slug"], "tema": t["id"], "categoria": "calculadoras", "titulo": meta["h1"], "idioma": loc,
                           "ruta_publicacion": idiomas.ruta_publicacion("calculadoras", t["slug"], loc), "_origen": origen})
        cls.fichas = fichas
        construir.incorporar_fabrica(fichas)
        construir.construir_indices_idioma(fichas)
        construir.construir_indice_calculadoras([f for f in fichas if f["idioma"] == "es"])
        construir.construir_indexacion()

    @classmethod
    def tearDownClass(cls):
        construir.RAIZ, construir.SITIO = cls.viejo

    def hreflangs(self, ruta):
        return dict(re.findall(r'<link rel="alternate" hreflang="([^"]*)" href="([^"]*)">', (construir.SITIO / ruta).read_text(encoding="utf-8")))

    def test_rutas_por_pais_y_lang(self):
        for loc, carpeta in (("en-us", "en-us/calculators"), ("de", "de/rechner"), ("fr", "fr/calculateurs"), ("it", "it/calcolatori")):
            f = next(f for f in self.fichas if f["idioma"] == loc)
            p = construir.SITIO / carpeta / f["slug"] / "index.html"
            self.assertTrue(p.exists(), p)
            self.assertIn(f'<html lang="{idiomas.info(loc)["lang"]}"', p.read_text(encoding="utf-8"))
            self.assertTrue((construir.SITIO / carpeta / "index.html").exists())  # índice del país
            self.assertIn(f'<html lang="{idiomas.info(loc)["lang"]}"', (construir.SITIO / carpeta / "index.html").read_text(encoding="utf-8"))

    def test_hreflang_reciprocos(self):
        base = construir.config_sitio()["url_base"].rstrip("/")
        conjuntos = []
        for f in self.fichas:
            rel = f["ruta_publicacion"][len("sitio/"):]
            h = self.hreflangs(rel)
            self.assertEqual(set(h), {"es-ES", "en-US", "de-DE", "fr-FR", "it-IT", "x-default"}, rel)
            self.assertEqual(h["x-default"], h["es-ES"])
            self.assertEqual(h[idiomas.info(f["idioma"])["hreflang"]], idiomas.url_publica(base, f["idioma"], f["slug"]))  # se incluye a sí misma
            conjuntos.append(h)
        self.assertTrue(all(c == conjuntos[0] for c in conjuntos))  # todas declaran el mismo conjunto: reciprocidad

    def test_indices_con_hreflang_y_canonical(self):
        h = self.hreflangs("calculadoras/index.html")
        self.assertEqual(set(h), {"es-ES", "en-US", "de-DE", "fr-FR", "it-IT", "x-default"})
        for carpeta in ("en-us/calculators", "de/rechner", "fr/calculateurs", "it/calcolatori"):
            txt = (construir.SITIO / carpeta / "index.html").read_text(encoding="utf-8")
            self.assertIn('rel="canonical"', txt)
            self.assertIn('property="og:locale"', txt)
            self.assertEqual(self.hreflangs(carpeta + "/index.html"), h)

    def test_sitemap_con_todas_las_urls_y_alternativas(self):
        sm = (construir.SITIO / "sitemap.xml").read_text(encoding="utf-8")
        for f in self.fichas:
            self.assertIn(idiomas.url_publica(construir.config_sitio()["url_base"].rstrip("/"), f["idioma"], f["slug"]), sm)
        self.assertIn('xmlns:xhtml="http://www.w3.org/1999/xhtml"', sm)
        self.assertGreaterEqual(sm.count('hreflang="x-default"'), 5 + 5)  # páginas + índices

    def test_sin_hermanas_publicadas_no_se_declara_hreflang_a_paginas_inexistentes(self):
        solo = [f for f in self.fichas if f["idioma"] in ("es", "de")]
        txt = construir.ajustar_hreflang(self.fichas[0]["_origen"].read_text(encoding="utf-8"), solo[0], solo)
        self.assertEqual(set(re.findall(r'hreflang="([^"]*)"', txt)), {"es-ES", "de-DE", "x-default"})
        txt = construir.ajustar_hreflang(self.fichas[0]["_origen"].read_text(encoding="utf-8"), solo[0], solo[:1])
        self.assertNotIn("hreflang", txt)

    def test_paginas_locales_enlazan_los_textos_legales_en_espanol(self):
        f = next(f for f in self.fichas if f["idioma"] == "fr")
        txt = (construir.SITIO / "fr/calculateurs" / f["slug"] / "index.html").read_text(encoding="utf-8")
        self.assertIn("../../../aviso-legal.html", txt)
        self.assertIn("../../../privacidad.html", txt)


if __name__ == "__main__":
    unittest.main()
