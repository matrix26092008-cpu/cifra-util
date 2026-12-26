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
VARIANTES = sorted(f["id"] for f in REG["formulas"] if "__" in f["id"] and f["id"].split("__")[0] in IDS)  # una por país e idioma (EE. UU., Alemania, Francia, Italia)
TEMAS = catalogo()
R_ROBOT = json.loads((FAB / "config.json").read_text(encoding="utf-8"))["robot"]


def html_sintetico(f):
    """Página mínima con los mismos bloques <script> que genera la estación 5 (datos + cálculo puro)."""
    h = ""
    dv = calc.datos_calculadora(f)
    if dv:
        h += '<script id="calc-datos">var DATOS=' + json.dumps(dv["datos"]) + ";</script>\n"
    return h + '<script id="calc-puro">\n' + (calc.dir_calculadora(f["id"]) / "puro.js").read_text(encoding="utf-8") + "\n</script>"


class Registro(unittest.TestCase):
    def test_estan_las_cinco_con_fuente_url_y_casos(self):
        # Las cinco originales y sus variantes siguen; las nuevas (fabrica/nuevas/integradas) se validan igual abajo.
        self.assertTrue(set(IDS + VARIANTES) <= {f["id"] for f in REG["formulas"]})
        self.assertEqual(len(VARIANTES), 18)
        for f in REG["formulas"]:
            self.assertEqual(calc.validar_registro(f, f["id"], REG), [], f["id"])
            self.assertGreaterEqual(len(f["casos_prueba"]), 5)
            self.assertTrue(f["url_fuente"].startswith("https://"))
            self.assertIn(f["tipo_fuente"], ("oficial", "publicacion_cientifica"))

    def test_1rm_es_publicacion_cientifica_no_oficial(self):
        self.assertEqual(calc.formula("repeticion_maxima_1rm")["tipo_fuente"], "publicacion_cientifica")
        self.assertTrue(all(calc.formula(i)["tipo_fuente"] == "oficial" for i in IDS + VARIANTES if not i.startswith("repeticion_maxima_1rm")))
        self.assertTrue(all(calc.formula(i)["tipo_fuente"] == "publicacion_cientifica" for i in VARIANTES if i.startswith("repeticion_maxima_1rm")))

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


class DatosIncrustados(unittest.TestCase):
    """`usa_datos` elige el conjunto de datos que se incrusta: vivienda (también con true o la lista de ficheros) o IPC."""

    def test_conjuntos(self):
        self.assertIsNone(calc.conjunto_datos({"id": "x"}))
        self.assertEqual(calc.conjunto_datos({"usa_datos": True}), "vivienda")
        self.assertEqual(calc.conjunto_datos({"usa_datos": ["vivienda_valor_tasado.json"]}), "vivienda")
        self.assertEqual(calc.conjunto_datos({"usa_datos": "ipc_espana"}), "ipc_espana")
        with self.assertRaises(ValueError):
            calc.conjunto_datos({"id": "x", "usa_datos": "no_existe"})

    def test_periodo_txt_trimestre_y_mes(self):
        self.assertEqual(calc.periodo_txt("2026T2"), "2.º trimestre de 2026")
        self.assertEqual(calc.periodo_txt("2025-12"), "diciembre de 2025")

    def test_ipc_recibe_sus_datos(self):
        f = calc.formula("inflacion_ipc")
        if f is None:
            self.skipTest("inflacion_ipc aún no integrada")
        dv = calc.datos_calculadora(f)
        d = dv["datos"]
        self.assertEqual((d["primero"], d["ultimo"]), ("2002-01", dv["periodo"]))
        self.assertRegex(dv["periodo"], r"^\d{4}-\d{2}$")
        self.assertEqual(len(d["v"]), (int(d["ultimo"][:4]) - 2002) * 12 + int(d["ultimo"][5:]))
        for c in ("id", "organismo", "operacion", "tabla", "url", "url_pagina", "cita", "fecha_descarga", "ultima_actualizacion_fuente"):
            self.assertTrue(dv["fuentes"][0][c], c)
        self.assertNotIn("zonas", d)
        self.assertIn("var DATOS={", html_sintetico(f))
        self.assertEqual(calc.probar_js(html_sintetico(f), f), [])
        self.assertIn("ultimo", calc.datos_calculadora(calc.formula("precio_vivienda_ambito"))["datos"])
        self.assertIn("zonas", calc.datos_calculadora(calc.formula("precio_vivienda_ambito"))["datos"])


class Formulas(unittest.TestCase):
    def test_casos_de_prueba_en_python(self):
        for i in IDS + VARIANTES:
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
        for i in IDS + VARIANTES:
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
        self.assertEqual(res[0]["d"]["error"], "pct_ingresos")  # los errores son códigos; el texto sale del idioma de la página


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
    def test_la_fabrica_produce_las_calculadoras_y_esperan_el_ok(self):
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
            self.assertEqual(len(cal), 5 + len(VARIANTES), [(p["slug"], p["estado"], p["motivo"]) for p in est["piezas"]])
            self.assertEqual({p["semaforo"] for p in cal}, {"verde"})
            self.assertEqual({p["estado"] for p in cal}, {"aprobada"})  # esperan el OK del titular, no se empaquetan solas
            self.assertEqual(est["contadores"]["empaquetadas"], 0)
            self.assertFalse((tmp / "listas_para_publicar").exists())
        finally:
            shutil.rmtree(tmp)


E5 = cargar_estacion("e5_construccion")
sys.path.insert(0, str(FAB / "estaciones"))
import idiomas  # noqa: E402

LOCALES = ("en-us", "de", "fr", "it")
MONEDA = {"en-us": "$", "de": "€", "fr": "€", "it": "€", "en-gb": "£"}


def pagina_de(tema):
    """Construye la página de una calculadora con su texto real (sin pasar por la fábrica) y devuelve (html, fórmula, meta)."""
    f = calc.formula(tema["formula"])
    meta, cuerpo = E5.leer_redaccion(FAB / "redaccion" / f"{tema['slug']}.md")
    meta["h1"] = meta.get("h1") or meta["titulo"]
    datos = {"periodo_datos": None, "actualizado": f["verificado_el"]}
    dv = calc.datos_calculadora(f)  # como la estación 4: las que usan datos oficiales los llevan incrustados
    if dv:
        datos.update({"periodo_datos": dv["periodo"], "datos_incrustados": dv["datos"], "fuentes_datos": dv["fuentes"],
                      "actualizado": max(fu["ultima_actualizacion_fuente"] for fu in dv["fuentes"])[:10]})
    return E5.construir_calculadora(tema, f, datos, meta, cuerpo), f, meta


class PaisesEIdiomas(unittest.TestCase):
    TEMAS_LOC = [t for t in TEMAS.values() if t.get("idioma", "es") != "es" and t["categoria"] == "calculadoras"]
    # las que ya tienen texto redactado (las nuevas lo reciben en la estación 5 antes de construirse)
    TEMAS_LOC_TEXTO = [t for t in TEMAS_LOC if (FAB / "redaccion" / f"{t['slug']}.md").exists()]

    def test_hay_cuatro_calculadoras_por_pais_y_ninguna_de_vivienda(self):
        for loc in LOCALES:
            grupos = sorted(t["grupo"] for t in self.TEMAS_LOC if t["idioma"] == loc)
            self.assertTrue({"1rm", "coche", "hipoteca", "interes"} <= set(grupos), loc)
            self.assertEqual(len(grupos), len(set(grupos)), loc)  # una versión por calculadora y país
        self.assertFalse([t for t in self.TEMAS_LOC if "vivienda" in t["formula"]])

    def test_hreflang_reciprocos_con_el_espanol_y_x_default(self):
        base = "https://ejemplo.test"
        for t in self.TEMAS_LOC:
            alt = idiomas.alternos_de(t, TEMAS, base)
            # solo las versiones que existen (p. ej. agua_diaria no tiene en-us: no hay fuente oficial de EE. UU. abierta)
            hay = {x.get("idioma", "es") for x in TEMAS.values() if x.get("grupo") == t["grupo"]}
            if len(hay) == 1:  # única versión (p. ej. length-converter-uk): no debe declarar alternativas que no existen
                self.assertEqual(alt, [], t["id"])
                continue
            esperado = [h for h, loc in (("es-ES", "es"), ("en-US", "en-us"), ("de-DE", "de"), ("fr-FR", "fr"), ("it-IT", "it"), ("en-GB", "en-gb"))
                        if loc in hay] + ["x-default"]
            self.assertEqual([h for h, _ in alt], esperado, t["id"])
            if "es" in hay:
                self.assertEqual(dict(alt)["x-default"], dict(alt)["es-ES"])
            else:  # grupo sin versión española (p. ej. coordenadas_polares): x-default es una de las que existen
                self.assertIn(dict(alt)["x-default"], [u for h, u in alt if h != "x-default"], t["id"])
            # reciprocidad: todas las versiones declaran exactamente el mismo conjunto
            for otro in (x for x in TEMAS.values() if x.get("grupo") == t["grupo"]):
                self.assertEqual(idiomas.alternos_de(otro, TEMAS, base), alt)
            self.assertIn(idiomas.url_publica(base, t["idioma"], t["slug"]), dict(alt).values())

    def test_urls_por_pais(self):
        pref = {"en-us": "/en-us/calculators/", "de": "/de/rechner/", "fr": "/fr/calculateurs/", "it": "/it/calcolatori/", "en-gb": "/en-gb/calculators/"}
        for t in self.TEMAS_LOC:
            self.assertEqual(idiomas.url_publica("https://x", t["idioma"], t["slug"]), f"https://x{pref[t['idioma']]}{t['slug']}/")
            self.assertEqual(idiomas.ruta_publicacion("calculadoras", t["slug"], t["idioma"]),
                             f"sitio{pref[t['idioma']]}{t['slug']}/index.html")

    def test_paginas_lang_moneda_seo_y_js_igual_que_python(self):
        cfg = json.loads((FAB / "config.json").read_text(encoding="utf-8"))["calidad"]
        for t in self.TEMAS_LOC_TEXTO:
            html, f, meta = pagina_de(t)
            loc = t["idioma"]
            self.assertIn(f'<html lang="{idiomas.info(loc)["lang"]}"', html, t["id"])
            self.assertEqual(f["idioma"], loc)
            self.assertEqual(E6.c_seo(html, meta, R_ROBOT, loc, E6._alternos(t)), [], t["id"])
            self.assertEqual(calc.probar_js(html, f), [], t["id"])
            self.assertEqual(E6.c_nota_metodo(html, cfg, f, loc), [], t["id"])
            self.assertEqual(E6.c_aviso(html, cfg, loc), [], t["id"])
            self.assertEqual(E6.c_fuente_calc(html, f, {}, loc), [], t["id"])
            self.assertEqual(E6.c_fecha_calc(html, f, {}, loc), [], t["id"])
            self.assertEqual(E6.c_html_seguro(html), [], t["id"])
            self.assertIn("aviso aviso-sobrio", html)
            self.assertIn('"priceCurrency": "' + idiomas.info(loc)["moneda"] + '"', html)
            self.assertRegex(html, r'"locale":\s*"' + idiomas.info(loc)["js_locale"] + '"')
            if "cuota" in f["modulo"] or "coche" in f["modulo"] or "interes" in f["modulo"]:
                self.assertIn(f'<span class="cx-uni">{MONEDA[loc]}', html, t["id"])  # «€» o «€/kWh»
            # los textos de la página no son los del español
            self.assertNotIn("Tu caso concreto puede variar.", html)
            # el cálculo, expuesto con el formato del país
            self.assertEqual(E6.c_cifras(" ".join([meta["titulo"], meta["entradilla"], E5.texto_plano(E5.leer_redaccion(FAB / "redaccion" / f"{t['slug']}.md")[1])]),
                                         calc.cifras_citables(f), cfg, loc), [], t["id"])

    def test_formato_de_numeros_y_fechas_por_pais(self):
        self.assertEqual(idiomas.numero(1234567.891, 2, "en-us"), "1,234,567.89")
        self.assertEqual(idiomas.numero(1234567.891, 2, "de"), "1.234.567,89")
        self.assertEqual(idiomas.numero(1234567.891, 2, "fr"), "1\u202f234\u202f567,89")
        self.assertEqual(idiomas.fecha("2026-12-15", "en-us"), "12/15/2026")
        self.assertEqual(idiomas.fecha("2026-12-15", "de"), "15.12.2026")
        self.assertEqual(idiomas.fecha("2026-12-15", "es"), "15/12/2026")
        self.assertEqual([round(v, 2) for _, v, _ in idiomas.numeros_en_texto("pagas $1,769.79 al mes", "en-us")], [1769.79])
        self.assertEqual([v for _, v, _ in idiomas.numeros_en_texto("zahlen Sie 1.602,00 €", "de")], [1602.0])

    def test_un_numero_en_formato_ajeno_o_inventado_da_rojo(self):
        cfg = json.loads((FAB / "config.json").read_text(encoding="utf-8"))["calidad"]
        f = calc.formula("hipoteca_cuota_francesa__en-us")
        cit = calc.cifras_citables(f)
        self.assertEqual(E6.c_cifras("The payment is $1,769.79 a month.", cit, cfg, "en-us"), [])
        self.assertTrue(E6.c_cifras("The payment is $1,771.04 a month.", cit, cfg, "en-us"))

    def test_los_casos_de_las_variantes_estan_en_su_moneda_y_unidades(self):
        f = calc.formula("repeticion_maxima_1rm__en-us")
        self.assertTrue(any(c["entrada"]["peso"] == 185.0 for c in f["casos_prueba"]))  # libras
        for i in VARIANTES:
            self.assertGreaterEqual(len(calc.formula(i)["casos_prueba"]), 5, i)

    def test_los_dominios_de_cada_pais_son_oficiales(self):
        for i in VARIANTES:
            f = calc.formula(i)
            if f["tipo_fuente"] == "oficial":
                self.assertIn(f["url_fuente"].split("/")[2], REG["dominios_oficiales"], i)


if __name__ == "__main__":
    unittest.main()
