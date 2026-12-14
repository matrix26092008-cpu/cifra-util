"""Tests de los datos procesados contra celdas concretas de los ficheros oficiales.

Cada valor esperado se ha leído directamente de la hoja indicada del Excel del Ministerio
(descarga del 14/12/2026, publicación del 2.º trimestre de 2026). Si la fuente revisa
cifras en una nueva publicación, estos tests fallarán a propósito: hay que revisarlos.

Ejecutar: .venv/bin/python -m unittest discover -s tests -v
"""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DATA = RAIZ / "data"


def cargar(n):
    return json.loads((DATA / n).read_text(encoding="utf-8"))


def obs(tabla, zona, periodo, campo="valor"):
    for s in tabla["series"]:
        if s.get("zona") == zona or s.get("municipio") == zona:
            for o in s["observaciones"]:
                if o["periodo"] == periodo:
                    return o.get(campo), o.get("codigo_fuente")
    return "NO_EXISTE", None


class ValorTasado(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = cargar("vivienda_valor_tasado.json")

    def test_ultimo_periodo(self):
        self.assertEqual(self.d["ultimo_periodo"], "2026T2")

    def test_celdas_tabla1(self):
        t = self.d["tablas"]["total"]
        casos = {  # 35101000.xls, hoja '2023, 2024, 2025, 2026'
            ("ES", "2023T1"): 1788.4, ("ES", "2026T2"): 2355.0, ("P04", "2026T2"): 1492.6,
            ("CA13", "2026T2"): 4089.6, ("P08", "2026T2"): 3204.2, ("CA19", "2026T2"): 2164.5,
            ("CEML", "2026T2"): 2184.9, ("P32", "2026T2"): 1070.3, ("P01", "2026T2"): 2531.3,
        }
        for (z, p), v in casos.items():
            self.assertEqual(obs(t, z, p)[0], v, f"{z} {p}")

    def test_celdas_antiguedad(self):
        self.assertEqual(obs(self.d["tablas"]["hasta5"], "ES", "2024T1")[0], 2199.3)  # 35101500.xls
        self.assertEqual(obs(self.d["tablas"]["hasta5"], "ES", "2026T2")[0], 2736.6)
        self.assertEqual(obs(self.d["tablas"]["mas5"], "ES", "2024T1")[0], 1855.8)    # 35102000.xls
        self.assertEqual(obs(self.d["tablas"]["mas5"], "ES", "2026T2")[0], 2342.5)

    def test_variacion_publicada_guardada(self):
        s = next(x for x in self.d["tablas"]["total"]["series"] if x["zona"] == "ES")
        self.assertEqual(s["variacion_publicada"]["periodo"], "2026T2")
        self.assertEqual(s["variacion_publicada"]["trimestral"], 1.7)
        self.assertEqual(s["variacion_publicada"]["anual"], 12.5)

    def test_52_provincias_cubiertas(self):
        zonas = {s["zona"] for s in self.d["tablas"]["total"]["series"]}
        te = cargar("territorio.json")
        for z in te["zonas"]:
            if z["tipo"] == "provincia":
                self.assertIn(z.get("equivale_a", z["id"]), zonas, z["nombre"])


class Suelo(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = cargar("vivienda_suelo.json")

    def test_celdas(self):
        t = self.d["tablas"]
        self.assertEqual(obs(t["total"], "ES", "2004T1")[0], 206.47)   # 36400500.xls
        self.assertEqual(obs(t["total"], "ES", "2026T2")[0], 207.76)
        self.assertEqual(obs(t["t5"], "ES", "2004T1")[0], 501.27)      # 36403000.xls
        self.assertEqual(obs(t["t5"], "ES", "2026T2")[0], 430.63)
        self.assertEqual(obs(t["t1"], "ES", "2004T1")[0], 56.6)        # 36401000.xls
        self.assertEqual(obs(t["t1"], "ES", "2026T2")[0], 82.04)
        self.assertEqual(obs(t["transacciones"], "ES", "2004T1")[0], 22106.0)  # 36100500.xls
        self.assertEqual(obs(t["transacciones"], "ES", "2026T2")[0], 7879.0)
        self.assertEqual(obs(t["transacciones"], "P04", "2004T1")[0], 325.0)

    def test_sin_dato_no_se_inventa(self):
        # Almería, municipios <1.000 hab., 4T 2004: la fuente publica '.'
        v, cod = obs(self.d["tablas"]["t1"], "P04", "2004T4")
        self.assertIsNone(v)
        self.assertEqual(cod, ".")

    def test_variacion_publicada(self):
        s = next(x for x in self.d["tablas"]["total"]["series"] if x["zona"] == "ES")
        self.assertEqual((s["variacion_publicada"]["trimestral"], s["variacion_publicada"]["anual"]), (10.6, 15.3))


class Coherencia(unittest.TestCase):
    """La variación interanual recalculada con las cifras guardadas coincide con la que publica la fuente."""

    def test_variaciones_publicadas(self):
        comprobadas = 0
        for fichero in ("vivienda_valor_tasado.json", "vivienda_suelo.json"):
            for nombre, t in cargar(fichero)["tablas"].items():
                for s in t["series"]:
                    v = s.get("variacion_publicada")
                    if not v or "anual" not in v:
                        continue
                    o = {x["periodo"]: x["valor"] for x in s["observaciones"]}
                    p = v["periodo"]
                    pa = f"{int(p[:4]) - 1}T{p[-1]}"
                    if o.get(p) and o.get(pa):
                        calc = round((o[p] / o[pa] - 1) * 100, 1)
                        self.assertLessEqual(abs(calc - v["anual"]), 0.11, f"{fichero}/{nombre}/{s['zona']}")
                        comprobadas += 1
        self.assertGreater(comprobadas, 400)


class Municipios(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = cargar("vivienda_valor_tasado_municipios.json")
        cls.t = cls.d["tablas"]["total"]

    def cod(self, nombre_ine, prov):
        return next(s["municipio"] for s in self.t["series"] if s["nombre_ine"] == nombre_ine and s["provincia"] == prov)

    def test_celdas(self):  # 35103500.xls, hoja 'T2A2026'
        alm = self.cod("Almería", "04")
        self.assertEqual(obs(self.t, alm, "2026T2"), (1796.4, None))
        self.assertEqual(obs(self.t, alm, "2026T2", "tasaciones")[0], 723)
        nijar = self.cod("Níjar", "04")
        self.assertEqual(obs(self.t, nijar, "2026T2")[0], 1328.7)

    def test_almunecar_en_granada(self):
        # En la fuente aparece tras los municipios de Córdoba sin provincia propia; es de Granada (INE).
        c = self.cod("Almuñécar", "18")
        self.assertTrue(c.startswith("18"))
        self.assertEqual(obs(self.t, c, "2026T2")[0], 3015.8)

    def test_cruce_completo(self):
        inf = json.loads((DATA / "informes" / "cruce_municipios.json").read_text(encoding="utf-8"))
        self.assertEqual(inf["resumen"]["sin_cruce"], 0)
        self.assertEqual(inf["resumen"]["ambiguos"], 0)


class Validador(unittest.TestCase):
    def ejecutar(self, obj):
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as f:
            json.dump(obj, f)
        r = subprocess.run([sys.executable, str(RAIZ / "scripts" / "validar_datos.py"), f.name], capture_output=True, text=True)
        Path(f.name).unlink()
        return r.returncode

    def test_datos_reales_pasan(self):
        r = subprocess.run([sys.executable, str(RAIZ / "scripts" / "validar_datos.py")], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout)

    def test_cifra_sin_periodo_falla(self):
        f = {"organismo": "X", "url": "https://www.ine.es/a", "url_pagina": "https://www.ine.es/b",
             "licencia": "https://www.ine.es/c", "fecha_descarga": "2026-12-14"}
        self.assertEqual(self.ejecutar({"fuente": f, "series": [{"periodo": "2026T2", "valor": 1}]}), 0)
        self.assertEqual(self.ejecutar({"fuente": f, "series": [{"valor": 1}]}), 1)

    def test_cifra_sin_fuente_falla(self):
        self.assertEqual(self.ejecutar({"series": [{"periodo": "2026T2", "valor": 1}]}), 1)

    def test_fuente_no_oficial_falla(self):
        f = {"organismo": "X", "url": "https://www.idealista.com/a", "url_pagina": "https://www.ine.es/b",
             "licencia": "https://www.ine.es/c", "fecha_descarga": "2026-12-14"}
        self.assertEqual(self.ejecutar({"fuente": f, "series": [{"periodo": "2026T2", "valor": 1}]}), 1)


class Sitio(unittest.TestCase):
    def test_sin_recursos_externos_ni_ejemplos(self):
        sitio = RAIZ / "sitio"
        self.assertTrue((sitio / "vivienda" / "comparador-precio-m2" / "index.html").exists(), "ejecuta scripts/construir.py")
        for p in sitio.rglob("*"):
            self.assertNotIn("ejemplos", p.name)
            if p.suffix == ".html":
                h = p.read_text(encoding="utf-8")
                for patron in ('src="http', "src='http", '<link rel="stylesheet"', "fetch(", "XMLHttpRequest", "document.cookie"):
                    self.assertNotIn(patron, h, f"{p.name}: {patron}")
                self.assertIn('data-hueco="cabecera" data-activo="false"', h)
                self.assertIn('id="banner-cookies" data-activo="false"', h)

    def test_aviso_visible(self):
        h = (RAIZ / "sitio" / "vivienda" / "comparador-precio-m2" / "index.html").read_text(encoding="utf-8")
        self.assertIn("Referencia orientativa, no es una tasación.", h)


if __name__ == "__main__":
    unittest.main()
