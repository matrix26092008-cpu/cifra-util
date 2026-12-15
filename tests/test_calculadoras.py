"""Tests de las calculadoras de la fábrica: fórmulas (Python y JavaScript), registro y control de calidad (rojo si algo falla).
Ejecutar: .venv/bin/python -m unittest discover -s tests -v"""
import copy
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

import calculadoras as calc  # noqa: E402
from catalogo import asignar_tema, catalogo  # noqa: E402
from seleccion import bloqueo  # noqa: E402


def cargar_estacion(nombre):
    spec = importlib.util.spec_from_file_location(nombre, FAB / "estaciones" / f"{nombre}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


E6 = cargar_estacion("e6_calidad")
REG = calc.registro()
IDS = ["hipoteca_cuota_francesa", "interes_compuesto_aportaciones", "coche_sueldo_necesario", "repeticion_maxima_1rm",
       "precio_vivienda_ambito"]
TEMAS = catalogo()
R_ROBOT = json.loads((FAB / "config.json").read_text(encoding="utf-8"))["robot"]


def html_sintetico(f):
    """Página mínima con los mismos bloques <script> que genera la estación 5 (datos + cálculo puro)."""
    h = ""
    if f.get("usa_datos"):
        h += '<script id="calc-datos">var DATOS=' + json.dumps(calc.datos_vivienda()["datos"]) + ";</script>\n"
    return h + '<script id="calc-puro">\n' + (calc.dir_calculadora(f["id"]) / "puro.js").read_text(encoding="utf-8") + "\n</script>"


class Registro(unittest.TestCase):
    def test_estan_las_cinco_con_fuente_url_y_casos(self):
        self.assertEqual(sorted(f["id"] for f in REG["formulas"]), sorted(IDS))
        for f in REG["formulas"]:
            self.assertEqual(calc.validar_registro(f, f["id"], REG), [], f["id"])
            self.assertGreaterEqual(len(f["casos_prueba"]), 5)
            self.assertTrue(f["url_fuente"].startswith("https://"))
            self.assertIn(f["tipo_fuente"], ("oficial", "publicacion_cientifica"))

    def test_1rm_es_publicacion_cientifica_no_oficial(self):
        self.assertEqual(calc.formula("repeticion_maxima_1rm")["tipo_fuente"], "publicacion_cientifica")
        self.assertTrue(all(calc.formula(i)["tipo_fuente"] == "oficial" for i in IDS if i != "repeticion_maxima_1rm"))

    def test_no_se_mezcla_con_el_registro_de_pensiones_e_impuestos(self):
        """formulas_verificadas.json es solo para pensiones/impuestos (verificación BOE/AEAT): ninguna calculadora figura ahí."""
        v = json.loads((FAB / "formulas_verificadas.json").read_text(encoding="utf-8"))
        self.assertFalse({f["id"] for f in v["formulas"]} & set(IDS))
        self.assertFalse({f["id"] for f in REG["formulas"]} & {f["id"] for f in v["formulas"]})

    def test_registro_incompleto_se_detecta(self):
        f = copy.deepcopy(calc.formula("hipoteca_cuota_francesa"))
        f["casos_prueba"] = f["casos_prueba"][:4]
        self.assertTrue(any("casos de prueba" in x for x in calc.validar_registro(f, f["id"], REG)))
        f = copy.deepcopy(calc.formula("hipoteca_cuota_francesa"))
        f["url_fuente"] = "https://ejemplo.invalid/x"
        self.assertTrue(any("dominios permitidos" in x for x in calc.validar_registro(f, f["id"], REG)))
        f = copy.deepcopy(calc.formula("hipoteca_cuota_francesa"))
        del f["fuente"]
        self.assertTrue(any("falta «fuente»" in x for x in calc.validar_registro(f, f["id"], REG)))
        self.assertTrue(calc.validar_registro(None, "no_existe", REG))


class Formulas(unittest.TestCase):
    def test_casos_de_prueba_en_python(self):
        for i in IDS:
            self.assertEqual(calc.probar_python(calc.formula(i)), [], i)

    def test_hipoteca_valor_conocido(self):
        m = calc.cargar_modulo(calc.formula("hipoteca_cuota_francesa"))
        self.assertAlmostEqual(m.calcular(100000, 0, 25, 3), 474.21, places=2)  # valor de referencia conocido
        d = m.detalle(200000, 40000, 25, 3)
        self.assertAlmostEqual(d["cuota"], 758.74, places=2)
        self.assertAlmostEqual(d["pct_financiado"], 80.0)
        self.assertEqual(d["meses"], 300)
        self.assertAlmostEqual(m.calcular(120000, 20000, 10, 0), 100000 / 120)  # TIN 0
        with self.assertRaises(ValueError):
            m.calcular(100000, 150000, 25, 3)

    def test_interes_compuesto(self):
        m = calc.cargar_modulo(calc.formula("interes_compuesto_aportaciones"))
        d = m.detalle(10000, 200, 5, 10)
        self.assertAlmostEqual(d["capital_final"], 47526.55, places=2)
        self.assertEqual(d["total_aportado"], 34000)
        self.assertEqual(len(d["tabla"]), 10)
        self.assertAlmostEqual(d["tabla"][-1]["capital"], d["capital_final"])
        self.assertAlmostEqual(m.calcular(5000, 100, 0, 5), 11000)

    def test_coche_directo_e_inverso_son_coherentes(self):
        m = calc.cargar_modulo(calc.formula("coche_sueldo_necesario"))
        base = dict(entrada=3000, anios=5, tin=7, seguro=60, combustible=90, mantenimiento=40, pct_ingresos=15)
        sueldo = m.calcular("directo", precio=18000, **base)
        self.assertAlmostEqual(sueldo, 3246.79, places=2)
        # con ese sueldo, el precio máximo del modo inverso es el precio del coche
        self.assertAlmostEqual(m.calcular("inverso", sueldo=sueldo, **base), 18000, places=4)
        with self.assertRaises(ValueError):
            m.calcular("directo", precio=18000, **dict(base, pct_ingresos=0))  # el porcentaje lo elige el usuario: obligatorio

    def test_1rm_a_mano(self):
        m = calc.cargar_modulo(calc.formula("repeticion_maxima_1rm"))
        d = m.detalle(100, 5)
        self.assertAlmostEqual(d["epley"], 100 * (1 + 5 / 30))
        self.assertAlmostEqual(d["brzycki"], 112.5)
        self.assertAlmostEqual(d["media"], (116.66666666666667 + 112.5) / 2)
        self.assertEqual([r["pct"] for r in d["tabla"]], [100, 95, 90, 85, 80, 75, 70, 65, 60, 55, 50])
        with self.assertRaises(ValueError):
            m.calcular(100, 11)  # fuera del rango de validez de las fórmulas

    def test_vivienda_ambito_y_respaldo(self):
        m = calc.cargar_modulo(calc.formula("precio_vivienda_ambito"))
        d = m.detalle(80, "CA13", "P28", "28079")
        self.assertEqual((d["ambito_tipo"], d["valor_m2"]), ("municipio", 5418.4))
        d = m.detalle(80, "CA13", "P28", "28079", "hasta5")  # el municipio no tiene dato por antigüedad: sube a la provincia
        self.assertEqual((d["ambito_tipo"], d["ambito_id"]), ("provincia", "CA13"))
        d = m.detalle(85, "CA07", "P34", "", "hasta5")  # Palencia sin dato hasta 5 años: comunidad
        self.assertEqual((d["ambito_tipo"], d["ambito_id"]), ("ccaa", "CA07"))
        self.assertEqual(m.detalle(70)["ambito_tipo"], "nacional")
        self.assertEqual(m.detalle(70)["periodo"], m.ultimo_periodo())


class JavaScript(unittest.TestCase):
    """El mismo cálculo escrito en JS (el que va en la página) da lo mismo que Python y que los esperados, ejecutado con node."""

    def test_js_igual_que_python_en_todos_los_casos(self):
        for i in IDS:
            f = calc.formula(i)
            self.assertEqual(calc.probar_js(html_sintetico(f), f), [], i)

    def test_js_roto_se_detecta(self):
        f = calc.formula("repeticion_maxima_1rm")
        roto = html_sintetico(f).replace("w*36/(37-r)", "w*35/(37-r)")
        self.assertNotEqual(roto, html_sintetico(f))
        fallos = calc.probar_js(roto, f)
        self.assertTrue(fallos and any("JavaScript" in x for x in fallos))

    def test_pagina_sin_calculo_se_detecta(self):
        self.assertTrue(calc.probar_js("<html></html>", calc.formula("hipoteca_cuota_francesa")))

    def test_js_valida_entradas(self):
        f = calc.formula("coche_sueldo_necesario")
        res = calc.ejecutar_js(calc.extraer_scripts(html_sintetico(f)), [
            {"modo": "directo", "precio": 18000, "entrada": 0, "anios": 5, "tin": 7, "seguro": 0, "combustible": 0, "mantenimiento": 0,
             "pct_ingresos": ""}])
        self.assertIsNone(res[0]["r"])  # sin porcentaje elegido no hay resultado
        self.assertIn("porcentaje", res[0]["d"]["error"])


class ControlDeCalidad(unittest.TestCase):
    def test_caso_que_falla_da_rojo(self):
        f = copy.deepcopy(calc.formula("hipoteca_cuota_francesa"))
        f["casos_prueba"][2]["esperado"] += 1  # esperado equivocado
        fallos = E6.c_formula_calc(f, f["id"])
        self.assertTrue(fallos and all(x.startswith("ROJO:") for x in fallos))
        sem, _, motivo = E6.veredicto({"formula_calc": fallos}, "calculadoras", R_ROBOT)
        self.assertEqual(sem, "rojo")
        self.assertIn("Fórmula y casos de prueba", motivo)

    def test_formula_sin_registrar_da_rojo(self):
        fallos = E6.c_formula_calc(None, "no_existe")
        self.assertTrue(fallos and fallos[0].startswith("ROJO:"))

    def test_js_incorrecto_da_rojo(self):
        f = calc.formula("hipoteca_cuota_francesa")
        roto = html_sintetico(f).replace("Math.pow(1+i,-n)", "Math.pow(1+i,-n-1)")
        fallos = E6.c_js_calc(roto, f)
        self.assertTrue(fallos)
        sem, _, _ = E6.veredicto({"js_calc": fallos}, "calculadoras", R_ROBOT)
        self.assertEqual(sem, "rojo")

    def test_todo_ok_en_calculadoras_es_verde_y_no_exige_ok_obligatorio(self):
        ok = {k: [] for k in ("fuente_oficial", "fecha_vigencia", "cifras", "texto_unico", "sin_duplicados", "aviso", "seo",
                              "formula_calc", "js_calc", "nota_metodo", "tests", "longitud", "terminos", "html_seguro")}
        sem, lista, _ = E6.veredicto(ok, "calculadoras", R_ROBOT)
        self.assertEqual(sem, "verde")
        self.assertIn("formula_calc", [c["id"] for c in lista])

    def test_nota_de_metodo_y_avisos(self):
        f = calc.formula("interes_compuesto_aportaciones")
        cfg = json.loads((FAB / "config.json").read_text(encoding="utf-8"))["calidad"]
        bien = ('<div class="aviso">La rentabilidad no está garantizada; esto no es asesoramiento financiero.</div>'
                '<p class="nota-metodo">Método. Tu caso concreto puede variar. <a href="x">Cómo</a></p>')
        self.assertEqual(E6.c_nota_metodo(bien, cfg, f), [])
        self.assertTrue(E6.c_nota_metodo(bien.replace("Tu caso concreto puede variar.", ""), cfg, f))
        self.assertTrue(E6.c_nota_metodo(bien.replace("La rentabilidad no está garantizada", "Rentable"), cfg, f))
        self.assertTrue(E6.c_nota_metodo("<p>sin nada</p>", cfg, f))

    def test_fuente_cientifica_debe_decir_que_no_es_oficial(self):
        f = calc.formula("repeticion_maxima_1rm")
        html = f'<a href="{f["url_fuente"]}">x</a>'
        self.assertTrue(E6.c_fuente_calc(html, f, {}))
        self.assertEqual(E6.c_fuente_calc(html + " publicación científica, no organismo oficial", f, {}), [])

    def test_cifra_inventada_en_el_texto_da_rojo(self):
        f = calc.formula("hipoteca_cuota_francesa")
        cfg = json.loads((FAB / "config.json").read_text(encoding="utf-8"))["calidad"]
        cit = calc.cifras_citables(f)
        self.assertEqual(E6.c_cifras("La cuota es de 758,74 € y el préstamo de 160.000 €.", cit, cfg), [])
        self.assertTrue(E6.c_cifras("La cuota es de 761,13 €.", cit, cfg))

    def test_catalogo_y_bloqueo(self):
        for tid in ("calc-hipoteca", "calc-interes-compuesto", "calc-coche-sueldo", "calc-1rm", "calc-precio-vivienda-zona"):
            self.assertEqual(TEMAS[tid]["categoria"], "calculadoras")
            self.assertIsNone(bloqueo(TEMAS[tid]), tid)
        malo = dict(TEMAS["calc-hipoteca"], formula="no_existe")
        self.assertIn("no está registrada", bloqueo(malo))
        self.assertEqual(asignar_tema("calculadora hipoteca primera vivienda", TEMAS), "calc-hipoteca")
        self.assertEqual(asignar_tema("calculadora 1rm press banca", TEMAS), "calc-1rm")
        self.assertEqual(asignar_tema("precio vivienda zaragoza", TEMAS), "viv-M50297")  # las páginas de zona siguen igual


@unittest.skipIf(os.environ.get("FABRICA_SIN_E2E"), "se omite cuando lo lanza el propio control de calidad")
class PuntaAPuntaCalculadoras(unittest.TestCase):
    def test_la_fabrica_produce_las_cinco_y_esperan_el_ok(self):
        tmp = Path(tempfile.mkdtemp())
        try:
            (tmp / "config.json").write_text(json.dumps({"max_paginas_dia": 50, "max_fraccion_categoria": 1.0, "aprobacion": "manual",
                                                          "calculadoras": {"siempre_candidatas": True}}),
                                             encoding="utf-8")
            dem = tmp / "demanda.csv"
            dem.write_text("consulta,impresiones,clics\ncalculadora hipoteca,10,1\n", encoding="utf-8")
            env = dict(os.environ, FABRICA_HOY="2026-12-14", FABRICA_SIN_E2E="1")
            r = subprocess.run([sys.executable, str(FAB / "ejecutar.py"), "--espacio", str(tmp), "--demanda", str(dem)],
                               capture_output=True, text=True, env=env)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            est = json.loads((tmp / "estado.json").read_text(encoding="utf-8"))
            cal = [p for p in est["piezas"] if p["categoria"] == "calculadoras"]
            self.assertEqual(len(cal), 5, [(p["slug"], p["estado"], p["motivo"]) for p in est["piezas"]])
            self.assertEqual({p["semaforo"] for p in cal}, {"verde"})
            self.assertEqual({p["estado"] for p in cal}, {"aprobada"})  # esperan el OK del titular, no se empaquetan solas
            self.assertEqual(est["contadores"]["empaquetadas"], 0)
            self.assertFalse((tmp / "listas_para_publicar").exists())
        finally:
            shutil.rmtree(tmp)


if __name__ == "__main__":
    unittest.main()
