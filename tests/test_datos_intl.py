"""Tests de los datos internacionales (data/intl_*.json): EE. UU., Alemania, Francia, Italia/BCE/Eurostat.

Los valores de ejemplo se han leído a mano en los ficheros oficiales (descarga del 15/12/2026).
Si la fuente revisa cifras en una nueva descarga, estos tests fallan a propósito: hay que revisarlos.
"""
import json
import re
import subprocess
import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DATA = RAIZ / "data"
RX_PERIODO = re.compile(r"^(\d{4}T[1-4]|\d{4}-\d{2}-\d{2}|\d{4}-\d{2}|\d{4})$")
FICHEROS = sorted(p.name for p in DATA.glob("intl_*.json"))


def cargar(n):
    return json.loads((DATA / n).read_text(encoding="utf-8"))


def recorrer(obj, ruta=""):
    """Recorre el JSON y devuelve (ruta, diccionario) de todos los objetos."""
    if isinstance(obj, dict):
        yield ruta, obj
        for k, v in obj.items():
            yield from recorrer(v, f"{ruta}.{k}")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from recorrer(v, f"{ruta}[{i}]")


def bloques_fuente(d):
    return [o["fuente"] for _, o in recorrer(d) if isinstance(o.get("fuente"), dict)]


class Generales(unittest.TestCase):
    def test_existen_los_ficheros_esperados(self):
        esperados = {"intl_alemania_indice_precios_vivienda_kreistypen.json", "intl_bce_tipos_hipoteca.json",
                     "intl_eeuu_ipc.json", "intl_eeuu_precio_vivienda_nueva.json",
                     "intl_eeuu_valor_vivienda_condados.json", "intl_eeuu_valor_vivienda_estados.json",
                     "intl_eurostat_indice_precios_vivienda.json", "intl_eurostat_ipca.json",
                     "intl_francia_precio_m2_departamentos.json", "intl_francia_precio_m2_municipios.json"}
        self.assertTrue(esperados <= set(FICHEROS), esperados - set(FICHEROS))

    def test_metadatos_de_fuente_completos(self):
        for f in FICHEROS:
            d = cargar(f)
            fuentes = bloques_fuente(d)
            self.assertTrue(fuentes, f"{f}: sin bloque fuente")
            for b in fuentes:
                for c in ("organismo", "estadistica", "url", "url_pagina", "licencia", "licencia_nombre", "cita", "fecha_descarga"):
                    self.assertTrue(b.get(c), f"{f}: fuente sin {c}")
                for c in ("url", "url_pagina", "licencia"):
                    self.assertTrue(b[c].startswith("https://"), f"{f}: {c} no es https")
                self.assertRegex(b["fecha_descarga"], r"^\d{4}-\d{2}-\d{2}$")
            self.assertTrue(d.get("unidad") and d.get("moneda"), f"{f}: falta unidad/moneda")
            self.assertTrue(d.get("notas_metodologicas"), f"{f}: faltan notas metodológicas")

    def test_toda_cifra_tiene_periodo_valido_y_no_es_negativa(self):
        # Excepciones legítimas con signo negativo: variaciones porcentuales (inflación/precios).
        ok_neg = re.compile(r"variacion|ipca|ipc|mensual_tasa_anual|anual_media")
        for f in FICHEROS:
            d = cargar(f)
            for ruta, o in recorrer(d):
                nums = {k: v for k, v in o.items() if isinstance(v, (int, float)) and not isinstance(v, bool)}
                if not nums:
                    continue
                p = o.get("periodo")
                self.assertIsInstance(p, str, f"{f}{ruta}: cifra sin periodo")
                self.assertRegex(p, RX_PERIODO, f"{f}{ruta}")
                if not ok_neg.search(f + ruta):
                    for k, v in nums.items():
                        self.assertGreaterEqual(v, 0, f"{f}{ruta}.{k} negativo")

    def test_validador_oficial_acepta_los_ficheros(self):
        r = subprocess.run([sys.executable, str(RAIZ / "scripts" / "validar_datos.py")] + [str(DATA / f) for f in FICHEROS],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_dominios_solo_oficiales(self):
        prohibidos = ("zillow", "redfin", "idealista", "immowelt", "seloger", "immobiliare", "freddiemac", "fanniemae", "realtor", "meilleursagents")
        for f in FICHEROS:
            txt = (DATA / f).read_text(encoding="utf-8").lower()
            for p in prohibidos:
                self.assertNotIn(p, txt, f"{f} menciona {p}")


class EEUU(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.e = cargar("intl_eeuu_valor_vivienda_estados.json")
        cls.c = cargar("intl_eeuu_valor_vivienda_condados.json")
        cls.n = cargar("intl_eeuu_precio_vivienda_nueva.json")

    def test_50_estados_y_dc(self):
        for t in ("acs_1_ano", "acs_5_anos"):
            est = self.e["tablas"][t]["estados"]
            self.assertEqual(len(est), 51)
            self.assertIn("11", {x["zona"] for x in est})   # DC
            self.assertNotIn("72", {x["zona"] for x in est})  # sin Puerto Rico

    def test_valores_estados_leidos_en_la_fuente(self):
        e1 = {x["zona"]: x for x in self.e["tablas"]["acs_1_ano"]["estados"]}
        self.assertEqual(e1["01"]["valor"], 246500)   # Alabama, ACS 1 año 2025
        self.assertEqual(e1["06"]["valor"], 770700)   # California
        self.assertEqual(e1["01"]["periodo"], "2025")
        e5 = {x["zona"]: x for x in self.e["tablas"]["acs_5_anos"]["estados"]}
        self.assertEqual(e5["01"]["valor"], 209900)
        self.assertEqual(e5["01"]["periodo"], "2024")
        self.assertEqual(e5["01"]["periodo_detalle"], "2020-2024")

    def test_condados(self):
        c = {x["zona"]: x for x in self.c["condados"]}
        self.assertEqual(len(c), 3144)
        self.assertEqual(c["06037"]["valor"], 834200)  # Los Angeles County
        self.assertEqual(c["01001"]["valor"], 207200)  # Autauga County
        self.assertTrue(all(x["valor"] is None or x["valor"] > 0 for x in c.values()))
        self.assertLess(sum(1 for x in c.values() if x["valor"] is None), 50)

    def test_aviso_valor_declarado(self):
        self.assertIn("DECLARADO", " ".join(self.e["notas_metodologicas"]))

    def test_vivienda_nueva(self):
        regs = {r["zona"]: r for r in self.n["regiones"]}
        self.assertEqual(set(regs), {"US", "Northeast", "Midwest", "South", "West"})
        t = {o["periodo"]: o for o in regs["US"]["trimestral"]}
        self.assertEqual(t["2026T3"]["mediana"], 393300)
        a = {o["periodo"]: o for o in regs["US"]["anual"]}
        self.assertEqual(a["2025"]["mediana"], 417400)
        m = {o["periodo"]: o for o in self.n["nacional_mensual"]["observaciones"]}
        self.assertEqual(m["2026-10"]["mediana"], 391300)

    def test_ipc(self):
        d = cargar("intl_eeuu_ipc.json")
        idx = {o["periodo"]: o["indice"] for o in d["serie"]["indice_mensual"]}
        self.assertEqual(idx["2026-11"], 336.04)
        self.assertEqual(d["serie"]["id"], "CUUR0000SA0")


class Francia(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = cargar("intl_francia_precio_m2_departamentos.json")
        cls.m = cargar("intl_francia_precio_m2_municipios.json")

    def test_departamentos(self):
        deps = {x["zona"]: x for x in self.d["departamentos"]}
        self.assertEqual(len(deps), 97)  # 101 menos 57, 67, 68 (Alsacia-Mosela) y 976 (Mayotte)
        for faltan in ("57", "67", "68", "976"):
            self.assertNotIn(faltan, deps)
        for ok in ("2A", "2B", "75", "971", "974"):
            self.assertIn(ok, deps)
        self.assertTrue(all(x["nombre"] for x in deps.values()))

    def test_valores_plausibles_y_periodo(self):
        self.assertEqual(self.d["periodo"], "2025")
        for x in self.d["departamentos"]:
            for t in ("appartement", "maison"):
                b = x[t]
                self.assertIsNotNone(b, x["zona"])
                self.assertEqual(b["periodo"], "2025")
                self.assertTrue(100 <= b["mediana_eur_m2"] <= 30000)
                self.assertGreaterEqual(b["n_transacciones"], 1)
        paris = next(x for x in self.d["departamentos"] if x["zona"] == "75")
        self.assertTrue(7000 <= paris["appartement"]["mediana_eur_m2"] <= 12000)

    def test_municipios_minimo_transacciones(self):
        self.assertGreater(len(self.m["municipios"]), 3000)
        for x in self.m["municipios"]:
            blq = [x[t] for t in ("appartement", "maison") if x[t]]
            self.assertTrue(blq, x["zona"])
            for b in blq:
                self.assertGreaterEqual(b["n_transacciones"], 20)
                self.assertTrue(100 <= b["mediana_eur_m2"] <= 30000)

    def test_declara_calculo_propio(self):
        for d in (self.d, self.m):
            self.assertTrue(d["calculo_propio"])
            self.assertIn("CÁLCULO PROPIO", " ".join(d["notas_metodologicas"]))
            self.assertIn("Vente", " ".join(d["notas_metodologicas"]))


class AlemaniaEuropa(unittest.TestCase):
    def test_destatis_solo_indices(self):
        d = cargar("intl_alemania_indice_precios_vivienda_kreistypen.json")
        self.assertEqual(len(d["series"]), 10)  # 5 tipos de distrito x 2 tipos de vivienda
        s = next(x for x in d["series"] if x["zona"] == "metropolen" and x["tipo_vivienda"] == "eigentumswohnungen")
        idx = {o["periodo"]: o["valor"] for o in s["indice"]}
        self.assertEqual(idx["2026T2"], 99.5)
        self.assertIn("SOLO ÍNDICES", " ".join(d["notas_metodologicas"]))
        for x in d["series"]:
            self.assertGreaterEqual(len(x["indice"]), 40)

    def test_bce(self):
        d = cargar("intl_bce_tipos_hipoteca.json")
        self.assertEqual({s["zona"] for s in d["series"]}, {"DE", "FR", "IT", "ES"})
        for s in d["series"]:
            self.assertRegex(s["clave_serie"], r"^MIR\.M\.[A-Z]{2}\.B\.A2C\.AM\.R\.A\.2250\.EUR\.N$")
            self.assertTrue(s["descripcion_oficial"])
            self.assertEqual(len(s["observaciones"]), 24)
            self.assertEqual(s["ultima"], s["observaciones"][-1])
            self.assertTrue(all(0 <= o["valor"] < 15 for o in s["observaciones"]))
        de = next(s for s in d["series"] if s["zona"] == "DE")
        self.assertEqual(de["ultima"]["periodo"], "2026-10")
        self.assertEqual(de["ultima"]["valor"], 4.26)

    def test_eurostat(self):
        h = cargar("intl_eurostat_indice_precios_vivienda.json")
        self.assertEqual({s["zona"] for s in h["series"]}, {"DE", "FR", "IT", "ES"})
        for s in h["series"]:
            self.assertGreaterEqual(len(s["indice"]["observaciones"]), 40)
            self.assertTrue(all(o["valor"] > 0 for o in s["indice"]["observaciones"]))
        i = cargar("intl_eurostat_ipca.json")
        for s in i["series"]:
            self.assertEqual(len(s["mensual_tasa_anual"]["observaciones"]), 24)
            self.assertGreaterEqual(len(s["anual_media"]["observaciones"]), 10)


if __name__ == "__main__":
    unittest.main()
