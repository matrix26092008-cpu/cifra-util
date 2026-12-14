"""Tests de la fábrica (Fase 2). Ejecutar: .venv/bin/python -m unittest discover -s tests -v"""
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
FAB = RAIZ / "fabrica"
sys.path.insert(0, str(FAB / "lib"))
sys.path.insert(0, str(RAIZ / "scripts"))

from catalogo import asignar_tema, catalogo  # noqa: E402
from fabrica_comun import fmt_num, numeros_en_texto  # noqa: E402


def cargar_estacion(nombre):
    spec = importlib.util.spec_from_file_location(nombre, FAB / "estaciones" / f"{nombre}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


E1, E2, E6 = cargar_estacion("e1_radar"), cargar_estacion("e2_selector"), cargar_estacion("e6_calidad")
CFG = json.loads((FAB / "config.json").read_text(encoding="utf-8"))["calidad"]
TEMAS = catalogo()


class Radar(unittest.TestCase):
    def test_asignacion(self):
        self.assertEqual(asignar_tema("precio vivienda zaragoza", TEMAS), "viv-M50297")  # municipio con dato propio
        self.assertEqual(asignar_tema("precio m2 almuñecar", TEMAS), "viv-M18017")
        self.assertEqual(asignar_tema("precio suelo provincia de teruel", TEMAS), "viv-P44")
        self.assertEqual(asignar_tema("tramos irpf 2026", TEMAS), "imp-irpf-escala-estatal")
        self.assertIsNone(asignar_tema("mejor barrio para vivir", TEMAS))
        self.assertIsNone(asignar_tema("granada", TEMAS))  # sin término de vivienda

    def test_formato_search_console(self):
        with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False, encoding="utf-8") as f:
            f.write("Consultas principales,Clics,Impresiones,CTR,Posición\nprecio vivienda soria,12,340,3.5%,8.1\nmal,-1,2,1%,1\n")
        filas, descartes = E1.leer_demanda(Path(f.name))
        os.unlink(f.name)
        self.assertEqual(len(filas), 1)
        self.assertEqual((filas[0]["clics"], filas[0]["impresiones"]), (12, 340))
        self.assertEqual(len(descartes), 1)


class Selector(unittest.TestCase):
    def cand(self, n, cat="vivienda"):
        return [{"tema": f"{cat}-{i}", "categoria": cat, "puntuacion": 100 - i} for i in range(n)]

    def test_maximo_dia_y_categoria(self):
        c = self.cand(6) + self.cand(6, "pensiones") + self.cand(6, "impuestos")
        c.sort(key=lambda x: -x["puntuacion"])
        el, _ = E2.seleccionar(c, [], 5, 0.4, "2026-12-14")
        self.assertEqual(len(el), 5)
        for cat in ("vivienda", "pensiones", "impuestos"):
            self.assertLessEqual(sum(1 for x in el if x["categoria"] == cat), 2)

    def test_cuenta_lo_ya_hecho_hoy(self):
        reg = [{"tema": "x", "categoria": "vivienda", "estado": "empaquetada", "fecha": "2026-12-14"},
               {"tema": "y", "categoria": "vivienda", "estado": "esperando_redaccion", "fecha": "2026-12-14"},
               {"tema": "z", "categoria": "pensiones", "estado": "rechazada", "fecha": "2026-12-14"}]
        el, des = E2.seleccionar(self.cand(5), reg, 5, 0.4, "2026-12-14")
        self.assertEqual(el, [])  # vivienda ya tiene 2 hoy (los rechazos no cuentan)
        el, _ = E2.seleccionar(self.cand(5), reg, 5, 0.4, "2026-12-15")
        self.assertEqual(len(el), 2)

    def test_no_repite_y_bloquea_sin_formula(self):
        reg = [{"tema": "viv-P18", "categoria": "vivienda", "estado": "empaquetada", "fecha": "2026-01-01"}]
        c = [{"tema": "viv-P18", "categoria": "vivienda", "puntuacion": 9},
             {"tema": "imp-irpf-escala-estatal", "categoria": "impuestos", "puntuacion": 8}]
        el, des = E2.seleccionar(c, reg, 5, 0.4, "2026-12-14", TEMAS)
        self.assertEqual(el, [])
        self.assertIn("ya producido", des[0]["motivo"])
        self.assertIn("no está verificada contra BOE/AEAT", des[1]["motivo"])


class Calidad(unittest.TestCase):
    def test_numeros_en_espanol(self):
        self.assertEqual([(v, d) for _, v, d in numeros_en_texto("Sube un 14,8 % hasta 3320,5 €/m² con 11.686 tasaciones y 603.715 habitantes")],
                         [(14.8, 1), (3320.5, 1), (11686.0, 0), (603715.0, 0)])
        self.assertEqual(fmt_num(3320.5, 1), "3320,5")
        self.assertEqual(fmt_num(11686), "11.686")

    def test_cifra_inventada_rechaza(self):
        cit = [3320.5, 14.8, 2355.0]
        self.assertEqual(E6.c_cifras("Vale 3320,5 €/m², un 14,8 % más; en 2026 y en 3 años.", cit, CFG), [])
        self.assertEqual(E6.c_cifras("Vale unos 3321 €/m²", cit, CFG), [])        # menos decimales: permitido
        self.assertEqual(len(E6.c_cifras("Ha subido un 15,2 % y vale 3400 €", cit, CFG)), 2)
        self.assertEqual(len(E6.c_cifras("Hay 25.000 habitantes", cit, CFG)), 1)

    def test_plantilla_con_nombre_cambiado_rechaza(self):
        madrid = (FAB / "redaccion" / "precio-vivienda-municipio-madrid.md").read_text(encoding="utf-8")
        clon = madrid.replace("Madrid", "Granada").replace("madrileños", "granadinos")
        fallos, peor = E6.c_texto_unico(clon, {"madrid": madrid}, CFG)
        self.assertTrue(fallos)
        self.assertGreater(peor[0], 0.8)
        malaga = (FAB / "redaccion" / "precio-vivienda-municipio-malaga.md").read_text(encoding="utf-8")
        self.assertEqual(E6.c_texto_unico(malaga, {"madrid": madrid}, CFG)[0], [])

    def test_aviso_terminos_longitud_html(self):
        self.assertTrue(E6.c_aviso("<p>nada</p>", CFG))
        self.assertEqual(E6.c_aviso("Referencia orientativa, no es una tasación.", CFG), [])
        self.assertTrue(E6.c_terminos("según Idealista el precio...", CFG))
        self.assertTrue(E6.c_longitud("pocas palabras", CFG))
        self.assertTrue(E6.c_html_seguro('<script src="https://cdn.x/a.js"></script>'))

    def test_formula_sin_verificar_rechaza(self):
        f = E6.c_formula(TEMAS["pen-pensiones-minimas"])
        self.assertTrue(any("sin verificar contra BOE/AEAT" in x for x in f))


@unittest.skipIf(os.environ.get("FABRICA_SIN_E2E"), "se omite cuando lo lanza el propio control de calidad")
class PuntaAPunta(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.env = dict(os.environ, FABRICA_HOY="2026-12-14")

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def ejecutar(self, *args, env=None):
        return subprocess.run([sys.executable, str(FAB / "ejecutar.py"), "--espacio", str(self.tmp), *args],
                              capture_output=True, text=True, env=env or self.env)

    def test_demo_completa(self):
        r = self.ejecutar("--demanda", str(FAB / "demo" / "demanda_demo.csv"))
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        paquetes = sorted(p.name for p in (self.tmp / "paquetes" / "2026-12-14").iterdir() if p.is_dir())
        self.assertEqual(paquetes, ["precio-vivienda-municipio-madrid", "precio-vivienda-municipio-malaga"])
        est = json.loads((self.tmp / "estado.json").read_text(encoding="utf-8"))
        self.assertEqual(est["contadores"]["empaquetadas"], 2)
        self.assertTrue(all(e["estado"] == "ok" for e in est["estaciones"]))
        # Segunda pasada el mismo día: vivienda ya tiene su 40 % -> nada nuevo
        self.ejecutar("--demanda", str(FAB / "demo" / "demanda_demo.csv"))
        lote = (self.tmp / "trabajo" / "ACTUAL").read_text().strip()
        self.assertEqual(json.loads((self.tmp / "trabajo" / lote / "piezas.json").read_text()), [])

    def test_sin_texto_queda_esperando_y_pausa_detiene(self):
        env = dict(self.env, FABRICA_REDACCION=str(self.tmp / "redaccion_vacia"))
        r = self.ejecutar("--demanda", str(FAB / "demo" / "demanda_demo.csv"), env=env)
        self.assertEqual(r.returncode, 0)
        est = json.loads((self.tmp / "estado.json").read_text(encoding="utf-8"))
        self.assertEqual({p["estado"] for p in est["piezas"]}, {"esperando_redaccion"})
        self.assertTrue((self.tmp / "encargos" / "precio-vivienda-municipio-madrid.md").exists())
        (self.tmp / "PAUSA").write_text("x")
        r = self.ejecutar("--continuar", env=env)
        self.assertEqual(r.returncode, 3)


if __name__ == "__main__":
    unittest.main()
