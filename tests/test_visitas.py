"""Contador propio de visitas: validación de rutas (worker/ruta.js), scripts/leer_visitas.py,
control de calidad del beacon y reparto de visitas por página/categoría/país en el panel."""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
import urllib.error
from pathlib import Path
from types import SimpleNamespace

RAIZ = Path(__file__).resolve().parent.parent
for d in ("scripts", "fabrica/lib", "fabrica/estaciones", "fabrica"):
    sys.path.insert(0, str(RAIZ / d))

import leer_visitas as LV  # noqa: E402
import e6_calidad as E6  # noqa: E402
import estado_panel as EP  # noqa: E402


@unittest.skipUnless(shutil.which("node"), "node no disponible")
class ValidarRuta(unittest.TestCase):
    def validar(self, rutas):
        js = ("import {validarRuta} from %s; const r = JSON.parse(process.argv[1]);"
              "console.log(JSON.stringify(r.map(validarRuta)))" % json.dumps((RAIZ / "worker" / "ruta.js").as_uri()))
        out = subprocess.run(["node", "--input-type=module", "-e", js, json.dumps(rutas)], capture_output=True, text=True, check=True)
        return json.loads(out.stdout)

    def test_validas_e_invalidas(self):
        buenas = ["/", "/calculadoras/", "/en-us/calculators/mortgage-payment/", "/vivienda/precio-vivienda-municipio-a-coruna/",
                  "/de/rechner/x_y.z~1/", "/a%C3%B1o/"]
        malas = ["", "x", "calculadoras/", "/?a=1", "/#x", "/a b", "/a\n", "//evil.com", "/../x", "/a/./b", "/<script>", "/ñ/",
                 "/" + "a" * 200, 5, None]
        self.assertEqual(self.validar(buenas), buenas)
        self.assertEqual(self.validar(malas), [None] * len(malas))
        self.assertEqual(self.validar(["/" + "a" * 199]), ["/" + "a" * 199])


class LeerVisitas(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.csv = self.tmp / "visitas.csv"
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def test_filas_contador_ignora_lo_invalido(self):
        datos = {"generado": "x", "dias": {
            "2026-12-02": {"/b/": 2, "/a/": 1},
            "2026-12-01": {"/": 5, "/mal?x=1": 3, "sin-barra": 1, "/neg/": -1, "/txt/": "7", "/bool/": True},
            "ayer": {"/": 9}, "2026-12-03": "no"}}
        self.assertEqual(LV.filas_contador(datos), [["2026-12-01", "/", "5", "contador"], ["2026-12-02", "/a/", "1", "contador"],
                                                    ["2026-12-02", "/b/", "2", "contador"]])
        with self.assertRaises(LV.ErrorVisitas):
            LV.filas_contador({"generado": "x"})

    def test_conserva_otros_origenes_y_sustituye_contador(self):
        self.csv.write_text("fecha,url_o_slug,visitas,origen\n"
                            "2026-12-10,https://x.es/vivienda/p/,4,search_console\n"
                            "2026-12-11,/viejo/,9,contador\n"
                            "\n2026-12-12,slug-a,3,Search_Console\n", encoding="utf-8")
        LV.escribir(self.csv, LV.leer_otros(self.csv), [["2026-12-15", "/", "2", "contador"]])
        self.assertEqual(self.csv.read_text(encoding="utf-8").splitlines(),
                         ["fecha,url_o_slug,visitas,origen", "2026-12-10,https://x.es/vivienda/p/,4,search_console",
                          "2026-12-12,slug-a,3,Search_Console", "2026-12-15,/,2,contador"])

    def test_fichero_ausente_o_vacio(self):
        self.assertEqual(LV.leer_otros(self.csv), [])
        self.csv.write_text("", encoding="utf-8")
        self.assertEqual(LV.leer_otros(self.csv), [])

    def test_fallo_de_red_no_toca_el_fichero(self):
        original = "fecha,url_o_slug,visitas,origen\n2026-12-10,a,1,search_console\n"
        self.csv.write_text(original, encoding="utf-8")
        llamadas = []

        def abrir(req, timeout=None):
            llamadas.append(timeout)
            raise urllib.error.URLError("sin red")
        with self.assertRaises(LV.ErrorVisitas):
            LV.actualizar("https://x.invalid/_estadisticas.json", self.csv, intentos=3, abrir=abrir, dormir=lambda s: None)
        self.assertEqual(len(llamadas), 3)
        self.assertTrue(all(t for t in llamadas))
        self.assertEqual(self.csv.read_text(encoding="utf-8"), original)

    def test_respuesta_no_json_o_sin_dias_no_toca_el_fichero(self):
        original = "fecha,url_o_slug,visitas,origen\n"
        self.csv.write_text(original, encoding="utf-8")

        class R:
            def __init__(self, b): self.b = b
            def __enter__(self): return self
            def __exit__(self, *a): return False
            def read(self, n=-1): return self.b
        for cuerpo in (b"<html>", b"[1]", b'{"generado":"x"}'):
            with self.assertRaises(LV.ErrorVisitas):
                LV.actualizar("https://x.invalid/e", self.csv, intentos=1, abrir=lambda r, timeout=None, c=cuerpo: R(c))
            self.assertEqual(self.csv.read_text(encoding="utf-8"), original)

    def test_main_devuelve_1_si_falla_y_0_si_va_bien(self):
        self.assertEqual(LV.main(["--url", "http://127.0.0.1:1/x", "--csv", str(self.csv), "--intentos", "1", "--timeout", "1"]), 1)
        self.assertFalse(self.csv.exists())
        ok = self.tmp / "e.json"
        ok.write_text(json.dumps({"dias": {"2026-12-15": {"/": 3}}}), encoding="utf-8")
        self.assertEqual(LV.main(["--url", ok.as_uri(), "--csv", str(self.csv)]), 0)
        self.assertIn("2026-12-15,/,3,contador", self.csv.read_text(encoding="utf-8"))


class HtmlSeguroBeacon(unittest.TestCase):
    CSP = '<meta http-equiv="Content-Security-Policy" content="default-src \'none\'; connect-src \'self\'; base-uri \'none\'">'
    BASE = ('<div data-hueco="cabecera" data-activo="false"></div><div id="banner-cookies" data-activo="false"></div>')
    OK = ("<script>if(!navigator.webdriver&&navigator.sendBeacon){try{navigator.sendBeacon('/_c',location.pathname)}catch(e){}}</script>")

    def test_permite_solo_el_beacon_al_mismo_origen(self):
        self.assertEqual(E6.c_html_seguro(self.CSP + self.BASE + self.OK), [])
        mal = self.OK.replace("'/_c'", "'https://otro.es/x'")
        self.assertTrue(E6.c_html_seguro(self.CSP + self.BASE + mal))
        self.assertTrue(E6.c_html_seguro(self.CSP.replace("'self'", "https://otro.es") + self.BASE + self.OK))
        self.assertTrue(E6.c_html_seguro(self.BASE + self.OK))  # sin connect-src el beacon no funcionaría
        self.assertTrue(E6.c_html_seguro(self.CSP + self.BASE + "<script>fetch('/x')</script>"))

    def test_las_paginas_construidas_llevan_el_beacon(self):
        sys.path.insert(0, str(RAIZ / "scripts"))
        import construir
        h = construir.pagina("T", "d", "<p>x</p>", "")
        self.assertEqual(h.count("sendBeacon('/_c',location.pathname)"), 1)
        self.assertIn("connect-src 'self'", h)
        self.assertEqual(E6.c_html_seguro(h), [])
        for loc in ("en-us", "de", "fr", "it", "en-gb"):
            self.assertEqual(E6.c_html_seguro(construir.pagina("T", "d", "<p>x</p>", "../", loc=loc)), [])


class PanelVisitas(unittest.TestCase):
    def test_loc_de_ruta(self):
        for v, esperado in (("/", "es"), ("/calculadoras/x/", "es"), ("/en-us/calculators/x/", "en-us"), ("/de/rechner/x/", "de"),
                            ("/fr/calculateurs/", "fr"), ("/it/calcolatori/x/", "it"), ("https://a.es/de/rechner/x/", "de"),
                            ("/en-gb/calculators/x/", "en-gb"), ("slug-suelto", None)):
            self.assertEqual(EP.loc_de_ruta(v), esperado, v)

    def test_dashboard_reparte_por_pagina_categoria_idioma_y_dia(self):
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, True)
        hoy = EP.hoy()
        (tmp / "publicadas.csv").write_text("slug,url,fecha_publicacion\n", encoding="utf-8")
        (tmp / "visitas.csv").write_text(
            "fecha,url_o_slug,visitas,origen\n"
            f"{hoy},/,4,contador\n"
            f"{hoy},/calculadoras/calculadora-hipoteca-cuota-mensual/,3,contador\n"
            f"{hoy},/calculadoras/,2,contador\n"
            f"{hoy},/de/rechner/1rm-rechner-maximalkraft/,5,contador\n"
            f"{hoy},/fr/calculateurs/calculateur-1rm-repetition-maximale/,6,contador\n"
            f"{hoy},/it/calcolatori/calcolatore-1rm-ripetizione-massima/,7,contador\n"
            f"{hoy},/vivienda/precio-vivienda-municipio-adeje/,1,contador\n", encoding="utf-8")
        esp = SimpleNamespace(publicadas_p=tmp / "publicadas.csv", visitas_p=tmp / "visitas.csv", listas=tmp / "no")
        reg = [{"slug": "calculadora-hipoteca-cuota-mensual", "categoria": "calculadoras", "titulo": "Hipoteca", "estado": "aprobada"},
               {"slug": "1rm-rechner-maximalkraft", "categoria": "calculadoras", "titulo": "1RM", "estado": "aprobada", "idioma": "de"}]
        dash, avisos = EP.dashboard(esp, reg)
        self.assertEqual(avisos, [])
        self.assertEqual(dash["visitas_total"], 28)
        self.assertEqual(dash["serie_visitas"], [{"fecha": hoy, "visitas": 28}])
        idi = {x["idioma"]: x["visitas"] for x in dash["por_idioma"]}
        self.assertEqual(idi, {"es": 10, "en-us": 0, "de": 5, "fr": 6, "it": 7, "en-gb": 0})
        self.assertEqual(dash["por_categoria"]["calculadoras"]["visitas"], 3 + 5 + 6 + 7)  # es + de + fr + it
        top = {t["slug"] or t["titulo"]: t["visitas"] for t in dash["top_paginas"]}
        self.assertEqual(top["calculadora-hipoteca-cuota-mensual"], 3)
        self.assertEqual(top["Portada"], 4)
        self.assertEqual(top["1rm-rechner-maximalkraft"], 5)


if __name__ == "__main__":
    unittest.main()
