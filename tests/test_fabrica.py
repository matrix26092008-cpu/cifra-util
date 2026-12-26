"""Tests de la fábrica (Fase 2). Ejecutar: .venv/bin/python -m unittest discover -s tests -v"""
import re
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
# Los tests fijan su propio ritmo (el real lo decide el titular en fabrica/config.json)
RITMO = {"max_paginas_dia": 5, "max_fraccion_categoria": 0.4}


def cfg_prueba(**extra) -> str:
    return json.dumps(dict(RITMO, **extra))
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

    def test_el_texto_pegado_a_un_subtitulo_no_se_pierde(self):
        E5 = cargar_estacion("e5_construccion")
        self.assertEqual(E5.md_a_html("### Uno\nTexto **a**\nsigue.\n- p1\n- p2\n### Dos\n\nFin."),
                         "<h3>Uno</h3>\n<p>Texto <strong>a</strong> sigue.</p>\n<ul><li>p1</li><li>p2</li></ul>\n<h3>Dos</h3>\n<p>Fin.</p>")

    def test_tablas_listas_numeradas_y_cursivas(self):
        E5 = cargar_estacion("e5_construccion")
        self.assertEqual(E5.md_a_html("### T\n| A | B |\n|---|---:|\n| 1 | **2** |\nFin."),
                         '<h3>T</h3>\n<div class="tabla-scroll"><table><thead><tr><th>A</th><th>B</th></tr></thead>'
                         "<tbody><tr><td>1</td><td><strong>2</strong></td></tr></tbody></table></div>\n<p>Fin.</p>")
        self.assertEqual(E5.md_a_html("1. uno\n2. dos"), "<ol><li>uno</li><li>dos</li></ol>")
        self.assertEqual(E5.md_a_html("En\n12. línea partida, *así* y 2 * 3 * 4."),
                         "<p>En 12. línea partida, <em>así</em> y 2 * 3 * 4.</p>")

    def test_ningun_texto_deja_marcas_sin_convertir(self):
        E5 = cargar_estacion("e5_construccion")
        malos = []
        for f in (FAB / "redaccion").glob("*.md"):
            cuerpo = f.read_text(encoding="utf-8").split("---", 2)[-1]
            if re.search(r"<p>\||\|\s*:?-{2,}|\*\*|<p>1\. ", E5.md_a_html(cuerpo)):
                malos.append(f.name)
        self.assertEqual(malos, [])

    def test_citables_enormes_no_revientan(self):
        self.assertEqual(E6.c_cifras("Pesa 18,015 g", [18.015, 6.02214076e26], CFG), [])
        self.assertEqual(len(E6.c_cifras("Pesa 18,016 g", [18.015, 6.02214076e26], CFG)), 1)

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
        self.assertEqual(E6.c_aviso(CFG["aviso_obligatorio"], CFG), [])
        self.assertTrue(E6.c_terminos("según Idealista el precio...", CFG))
        self.assertTrue(E6.c_longitud("pocas palabras", CFG))
        self.assertTrue(E6.c_html_seguro('<script src="https://cdn.x/a.js"></script>'))

    def test_formula_sin_verificar_rechaza(self):
        f = E6.c_formula(TEMAS["pen-pensiones-minimas"])
        self.assertTrue(any("sin verificar contra BOE/AEAT" in x for x in f))


SIN_E2E = unittest.skipIf(os.environ.get("FABRICA_SIN_E2E"), "se omite cuando lo lanza el propio control de calidad")
DEMO = str(FAB / "demo" / "demanda_demo.csv")
MADRID, MALAGA = "precio-vivienda-municipio-madrid", "precio-vivienda-municipio-malaga"


class Robot(unittest.TestCase):
    """Semáforo del robot inspector con los criterios de config.json → «robot»."""
    R = json.loads((FAB / "config.json").read_text(encoding="utf-8"))["robot"]
    TODO_OK = {k: [] for k in ("fuente_oficial", "fecha_vigencia", "cifras", "texto_unico", "sin_duplicados", "aviso", "seo",
                               "tests", "longitud", "terminos", "html_seguro")}

    def test_verde_solo_si_todo_ok(self):
        sem, lista, motivo = E6.veredicto(dict(self.TODO_OK), "vivienda", self.R)
        self.assertEqual(sem, "verde")
        self.assertIsNone(motivo)
        self.assertEqual([c["id"] for c in lista[:7]], ["fuente_oficial", "fecha_vigencia", "cifras", "texto_unico",
                                                       "sin_duplicados", "aviso", "seo"])

    def test_dudas_dan_ambar(self):
        for cid in ("fuente_oficial", "fecha_vigencia", "texto_unico", "tests"):
            sem, _, motivo = E6.veredicto(dict(self.TODO_OK, **{cid: ["algo dudoso"]}), "vivienda", self.R)
            self.assertEqual(sem, "ambar", cid)
            self.assertIn("algo dudoso", motivo)
        c = dict(self.TODO_OK)
        del c["seo"]  # comprobación que no se pudo ejecutar: nunca verde
        self.assertEqual(E6.veredicto(c, "vivienda", self.R)[0], "ambar")

    def test_fallos_claros_dan_rojo_y_mandan_sobre_ambar(self):
        for cid in ("cifras", "sin_duplicados", "aviso", "seo"):
            self.assertEqual(E6.veredicto(dict(self.TODO_OK, **{cid: ["mal"]}), "vivienda", self.R)[0], "rojo", cid)
        self.assertEqual(E6.veredicto(dict(self.TODO_OK, cifras=["x"], texto_unico=["y"]), "vivienda", self.R)[0], "rojo")

    def test_pensiones_e_impuestos_siempre_ambar(self):
        for cat in ("pensiones", "impuestos"):
            sem, _, motivo = E6.veredicto(dict(self.TODO_OK, formula=[]), cat, self.R)
            self.assertEqual(sem, "ambar")
            self.assertIn("OK es obligatorio", motivo)

    def test_error_del_script_es_ambar(self):
        def revienta(*_):
            raise ValueError("roto")
        self.assertTrue(E6._seguro(revienta)[0].startswith("error del script"))

    def test_seo(self):
        html = ('<html lang="es"><title>' + "t" * 55 + '</title><meta name="description" content="' + "d" * 150 + '">'
                '<link rel="canonical" href="https://x/"><meta property="og:title" content="t"><meta property="og:description" '
                'content="d"><meta property="og:url" content="https://x/"><script type="application/ld+json">'
                '{"@type": "BreadcrumbList"}</script><h1>x</h1>')
        self.assertEqual(E6.c_seo(html, {"titulo": "Título"}, self.R), [])
        self.assertTrue(E6.c_seo(html.replace("t" * 55, "t" * 40), {"titulo": "Título"}, self.R))
        self.assertTrue(E6.c_seo(html.replace("BreadcrumbList", "Nada"), {"titulo": "Título"}, self.R))
        self.assertTrue(E6.c_seo(html, {"titulo": "t" * 71}, self.R))
        self.assertTrue(E6.c_seo(html.replace("<h1>x</h1>", ""), {"titulo": "Título"}, self.R))
        self.assertTrue(E6.c_seo(html.replace('lang="es"', ""), {"titulo": "Título"}, self.R))


class Despacho(unittest.TestCase):
    """Puerta del robot, rampa 5 → 20 → 50 → 100 y pausa de la publicación."""

    def setUp(self):
        import hashlib
        import despacho
        self.D = despacho
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        (self.tmp / "data").mkdir()
        self.cfg = {"max_paginas_dia": 400, "robot": {"siempre_ambar": ["pensiones", "impuestos"]},
                    "publicacion": {"escalones": [5, 20, 50, 100], "dias_por_escalon": 2, "rampa_desde": "2026-12-15",
                                    "publicacion_automatica": True}}
        self.reg = []
        for n in range(30):
            self.pagina(f"p{n:02d}", "verde")

    def pagina(self, slug, sem, cat="vivienda", por="robot", reg_sem=None, decision_por="robot"):
        import hashlib
        d = self.tmp / "listas_para_publicar" / slug
        d.mkdir(parents=True)
        (d / "index.html").write_text(f"<p>{slug}</p>", encoding="utf-8")
        sha = hashlib.sha256((d / "index.html").read_bytes()).hexdigest()
        ficha = {"pieza": slug, "slug": slug, "categoria": cat, "semaforo": sem, "sha256": sha,
                 "ruta_publicacion": f"sitio/{cat}/{slug}/index.html", "aprobacion": {"por": por}}
        (d / "ficha.json").write_text(json.dumps(ficha), encoding="utf-8")
        self.reg.append({"id": slug, "historial": [{"evento": "revision_robot", "semaforo": reg_sem or sem},
                                                   {"evento": "decision", "por": decision_por, "decision": "aprobar"}]})

    def plan(self, hoy="2026-12-15"):
        rp = self.tmp / "registro.json"
        rp.write_text(json.dumps(self.reg), encoding="utf-8")
        return self.D.plan(self.tmp, hoy, self.cfg, rp)

    def publicar(self, slugs, fecha):
        p = self.tmp / "data" / "publicadas.csv"
        filas = p.read_text(encoding="utf-8") if p.exists() else "slug,url,fecha_publicacion\n"
        p.write_text(filas + "".join(f"{s},https://x/{s}/,{fecha}\n" for s in slugs), encoding="utf-8")

    def test_rampa(self):
        pl = self.plan()
        self.assertEqual((pl["escalon_actual"], pl["tope_hoy"], len(pl["nuevas_hoy"]), len(pl["en_espera_tope"])), (1, 5, 5, 25))
        self.publicar(pl["nuevas_hoy"], "2026-12-15")
        pl = self.plan("2026-12-15")  # mismo día: el cupo ya está gastado
        self.assertEqual((len(pl["incluir"]), pl["nuevas_hoy"]), (5, []))
        pl = self.plan("2026-12-16")  # segundo día del primer escalón
        self.assertEqual(pl["tope_hoy"], 5)
        self.publicar(pl["nuevas_hoy"], "2026-12-16")
        pl = self.plan("2026-12-17")  # dos días con publicaciones: sube a 20
        self.assertEqual((pl["escalon_actual"], pl["tope_hoy"], len(pl["nuevas_hoy"])), (2, 20, 20))

    def test_puerta_del_robot(self):
        self.pagina("roja", "rojo")
        self.pagina("ambar-sin-ok", "ambar")
        self.pagina("ambar-con-ok", "ambar", por="titular", decision_por="titular")
        self.pagina("pension-verde", "verde", cat="pensiones")
        self.pagina("ficha-falsa", "verde", reg_sem="rojo")
        self.cfg["publicacion"]["escalones"] = [100]
        pl = self.plan()
        self.assertEqual(set(pl["bloqueadas"]), {"roja", "ambar-sin-ok", "pension-verde", "ficha-falsa"})
        self.assertIn("ambar-con-ok", pl["nuevas_hoy"])
        # página cambiada después de la revisión: fuera
        (self.tmp / "listas_para_publicar" / "p00" / "index.html").write_text("<p>otra</p>", encoding="utf-8")
        self.assertIn("p00", self.plan()["bloqueadas"])

    def test_sin_publicacion_automatica_solo_sale_lo_que_apruebas_tu(self):
        self.cfg["publicacion"]["publicacion_automatica"] = False
        self.publicar(["p00"], "2026-12-14")
        pl = self.plan()
        self.assertEqual(pl["nuevas_hoy"], [])
        self.assertEqual([f["slug"] for f in pl["incluir"]], ["p00"])
        self.pagina("con-tu-ok", "verde", por="titular", decision_por="titular")
        self.assertEqual(self.plan()["nuevas_hoy"], ["con-tu-ok"])

    def test_sin_escalones_no_hay_tope(self):
        self.cfg["publicacion"]["escalones"] = []
        pl = self.plan()
        self.assertEqual((len(pl["nuevas_hoy"]), pl["en_espera_tope"]), (30, []))

    def test_pausa(self):
        self.publicar(["p00"], "2026-12-14")
        (self.tmp / "data" / "PAUSA_PUBLICACION").write_text("pausa", encoding="utf-8")
        pl = self.plan()
        self.assertTrue(pl["pausada"])
        self.assertEqual(pl["nuevas_hoy"], [])
        self.assertEqual([f["slug"] for f in pl["incluir"]], ["p00"])  # lo ya publicado sigue


class EspacioDePrueba:
    """Ayudante: un espacio temporal aislado (sus data/, listas_para_publicar/, estado... viven dentro)."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.env = dict(os.environ, FABRICA_HOY="2026-12-14")
        # Los tests del flujo de aprobación usan el modo manual; el automático tiene su propio test
        (self.tmp / "config.json").write_text(cfg_prueba(aprobacion="manual"), encoding="utf-8")

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def ejecutar(self, *args, env=None):
        return subprocess.run([sys.executable, str(FAB / "ejecutar.py"), "--espacio", str(self.tmp), *args],
                              capture_output=True, text=True, env=env or self.env)

    def estado(self):
        return json.loads((self.tmp / "estado.json").read_text(encoding="utf-8"))

    def demo(self, env=None):
        r = self.ejecutar("--demanda", DEMO, env=env)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        return self.estado()

    def escribir_aprobaciones(self, decisiones, **extra):
        (self.tmp / "data").mkdir(exist_ok=True)
        doc = dict({"version": 1, "generado": "2026-12-14T20:00:00Z", "decisiones": decisiones}, **extra)
        (self.tmp / "data" / "aprobaciones.json").write_text(json.dumps(doc, ensure_ascii=False), encoding="utf-8")

    def decision(self, est, slug, decision, comentario="", fecha="2026-12-14T20:00:00Z"):
        p = next(x for x in est["piezas"] if x["slug"] == slug)
        return {"id": p["id"], "slug": slug, "lote": p["lote"], "titulo": p["titulo"], "decision": decision,
                "comentario": comentario, "fecha": fecha}

    def listas(self):
        d = self.tmp / "listas_para_publicar"
        return sorted(x.name for x in d.iterdir() if x.is_dir()) if d.exists() else []

    def avisos(self, tipo):
        return [a["texto"] for a in self.estado()["avisos"] if a["tipo"] == tipo]


@SIN_E2E
class PuntaAPunta(EspacioDePrueba, unittest.TestCase):
    def test_demo_completa(self):
        est = self.demo()
        # Tras pasar el control de calidad esperan TU decisión: nada se empaqueta solo
        self.assertEqual(sorted(p["slug"] for p in est["piezas"]), [MADRID, MALAGA])
        self.assertEqual({p["estado"] for p in est["piezas"]}, {"aprobada"})
        self.assertEqual({p["estacion"] for p in est["piezas"]}, {"e7"})
        self.assertEqual(sorted(est["esperando_ok"]), sorted(p["id"] for p in est["piezas"]))
        self.assertEqual(est["contadores"]["empaquetadas"], 0)
        self.assertEqual(est["contadores"]["esperando_ok"], 2)
        self.assertEqual(self.listas(), [])
        self.assertFalse((self.tmp / "paquetes").exists())
        self.assertTrue(all(e["estado"] == "ok" for e in est["estaciones"]))
        for p in est["piezas"]:  # ficha y vista previa para el panel
            self.assertTrue(p["fecha_qc"])
            self.assertEqual(p["ficha"]["url_fuente"][:8], "https://")
            self.assertRegex(p["ficha"]["qc"], r"^Aprobada · cifras \d+/\d+ · texto único \d,\d\d$")
            self.assertGreater(len(p["vista_previa"]["extracto"]), 100)
            self.assertLessEqual(len(p["vista_previa"]["extracto"]), 301)
            self.assertNotIn("<", p["vista_previa"]["extracto"])
            self.assertTrue(p["vista_previa"]["ruta"].endswith("/index.html"))
            self.assertEqual(p["comentarios_usuario"], [])
        for k in ("lote", "actualizado", "pausado", "estaciones", "contadores", "registro", "piezas", "esperando_ok", "ia",
                  "cola", "siguiente_tanda", "avisos", "dashboard"):
            self.assertIn(k, est)
        self.assertEqual(est["dashboard"]["creadas"], 2)
        self.assertTrue(all("fecha" in r and r["fecha"] == r["t"] for r in est["registro"]))
        # Segunda pasada el mismo día: vivienda ya tiene su 40 % -> nada nuevo
        self.ejecutar("--demanda", DEMO)
        lote = (self.tmp / "trabajo" / "ACTUAL").read_text().strip()
        self.assertEqual(json.loads((self.tmp / "trabajo" / lote / "piezas.json").read_text()), [])
        self.assertEqual(len(self.estado()["esperando_ok"]), 2)  # las del lote anterior siguen esperando

    def test_sin_texto_queda_esperando_y_pausa_detiene(self):
        env = dict(self.env, FABRICA_REDACCION=str(self.tmp / "redaccion_vacia"))
        r = self.ejecutar("--demanda", DEMO, env=env)
        self.assertEqual(r.returncode, 0)
        est = self.estado()
        self.assertEqual({p["estado"] for p in est["piezas"]}, {"esperando_redaccion"})
        self.assertTrue((self.tmp / "encargos" / f"{MADRID}.md").exists())
        (self.tmp / "PAUSA").write_text("x")
        r = self.ejecutar("--continuar", env=env)
        self.assertEqual(r.returncode, 3)


@SIN_E2E
class EstadoJs(EspacioDePrueba, unittest.TestCase):
    def test_estado_js_valido_y_escapado(self):
        from fabrica_comun import Espacio
        esp = Espacio(self.tmp)
        malo = "cierra </script> y separador \u2028 \u2029 fin"
        esp.log("t", "info", malo)
        js = (self.tmp / "estado.js").read_text(encoding="utf-8")
        pref = "window.ESTADO_FABRICA = "
        self.assertTrue(js.startswith(pref) and js.rstrip().endswith(";"))
        self.assertNotIn("</", js)
        self.assertNotIn("\u2028", js)
        self.assertNotIn("\u2029", js)
        self.assertIn("<\\/script>", js)
        datos = json.loads(js.rstrip()[len(pref):-1])
        self.assertEqual(datos["registro"][-1]["mensaje"], malo)  # el escape no altera el contenido
        self.assertEqual(datos["registro"][-1]["fecha"], datos["registro"][-1]["t"])
        self.assertEqual(datos, json.loads((self.tmp / "estado.json").read_text(encoding="utf-8")))
        self.assertFalse(list(self.tmp.glob("*.tmp")))  # escritura atómica: sin temporales
        if shutil.which("node"):
            self.assertEqual(subprocess.run(["node", "--check", str(self.tmp / "estado.js")], capture_output=True).returncode, 0)
            r = subprocess.run(["node", "-e", "const vm=require('vm'),fs=require('fs');const w={};vm.runInNewContext("
                                "fs.readFileSync(process.argv[1],'utf8'),{window:w});"
                                "console.log(w.ESTADO_FABRICA.registro.pop().mensaje)", str(self.tmp / "estado.js")],
                               capture_output=True, text=True)
            self.assertEqual(r.stdout.strip(), malo)

    def test_estado_solo_recalcula(self):
        r = self.ejecutar("--estado")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertTrue((self.tmp / "estado.js").exists() and (self.tmp / "estado.json").exists())
        self.assertFalse((self.tmp / "trabajo").exists())  # no ejecuta estaciones


@SIN_E2E
class TopesIA(EspacioDePrueba, unittest.TestCase):
    def test_tope_diario_no_crea_encargo_y_avisa(self):
        (self.tmp / "config.json").write_text(cfg_prueba(aprobacion="manual", ia={"tope_dia": 1, "tope_semana": 40}), encoding="utf-8")
        env = dict(self.env, FABRICA_REDACCION=str(self.tmp / "redaccion_vacia"))
        est = self.demo(env)
        self.assertEqual(len(list((self.tmp / "encargos").glob("*.md"))), 1)  # solo UN encargo: el segundo choca con el tope
        usos = json.loads((self.tmp / "ia_uso.json").read_text(encoding="utf-8"))
        self.assertEqual([(u["fecha"], u["tipo"]) for u in usos], [("2026-12-14", "redaccion")])
        self.assertEqual(est["ia"], {"hoy": 1, "tope_dia": 1, "semana": 1, "tope_semana": 40})
        self.assertEqual({p["estado"] for p in est["piezas"]}, {"esperando_redaccion"})
        pausadas = [p for p in est["piezas"] if "tope de IA" in (p["motivo"] or "")]
        self.assertEqual(len(pausadas), 1)
        avisos = [a for a in est["avisos"] if a["tipo"] == "pausa_tope"]
        self.assertEqual(len(avisos), 1)
        self.assertIn("tope diario", avisos[0]["texto"])
        self.assertTrue(any("tope de IA" in r["mensaje"] and r["nivel"] == "aviso" for r in est["registro"]))
        # Mismo día: reescribir el encargo ya contado no gasta tope y la pausada sigue sin encargo
        self.ejecutar("--continuar", env=env)
        self.assertEqual(len(json.loads((self.tmp / "ia_uso.json").read_text())), 1)
        self.assertEqual(len(list((self.tmp / "encargos").glob("*.md"))), 1)
        # Al día siguiente hay tope libre y la pieza en pausa recibe su encargo
        self.ejecutar("--continuar", env=dict(env, FABRICA_HOY="2026-12-15"))
        self.assertEqual(len(list((self.tmp / "encargos").glob("*.md"))), 2)
        self.assertEqual(len(json.loads((self.tmp / "ia_uso.json").read_text())), 2)

    def test_semana_es_ventana_de_7_dias_incluyendo_hoy(self):
        from unittest import mock
        from fabrica_comun import Espacio, escribir_json
        (self.tmp / "config.json").write_text(cfg_prueba(aprobacion="manual", ia={"tope_dia": 10, "tope_semana": 3}), encoding="utf-8")
        esp = Espacio(self.tmp)
        usos = [{"fecha": f, "pieza": f"p{i}", "tipo": "redaccion"}
                for i, f in enumerate(["2026-12-07", "2026-12-08", "2026-12-10", "2026-12-14"])]
        escribir_json(esp.ia_uso_p, usos)
        with mock.patch.dict(os.environ, {"FABRICA_HOY": "2026-12-14"}):
            c = esp.ia_conteo()
            self.assertEqual((c["hoy"], c["semana"]), (1, 3))  # el del día 7 (hace 7 días) ya no cuenta
            self.assertFalse(esp.ia_permite()[0])
        with mock.patch.dict(os.environ, {"FABRICA_HOY": "2026-12-15"}):
            self.assertEqual(esp.ia_conteo()["semana"], 2)  # ventana 9..15: cae fuera el del día 8
            self.assertTrue(esp.ia_permite()[0])
        with mock.patch.dict(os.environ, {"FABRICA_HOY": "2026-12-17"}):
            self.assertEqual(esp.ia_conteo()["semana"], 1)  # ventana 11..17: solo queda el del 14

    def test_ia_uso_corrupto_no_crea_encargos(self):
        (self.tmp / "ia_uso.json").write_text("{no es json", encoding="utf-8")
        env = dict(self.env, FABRICA_REDACCION=str(self.tmp / "redaccion_vacia"))
        self.demo(env)
        self.assertEqual(list((self.tmp / "encargos").glob("*.md")) if (self.tmp / "encargos").exists() else [], [])
        self.assertTrue(any("corrupto" in t for t in self.avisos("pausa_tope")))


@SIN_E2E
class Aprobacion(EspacioDePrueba, unittest.TestCase):
    def test_aprobar_una_y_pedir_cambios_a_otra(self):
        est = self.demo()
        comentario = "Explica mejor qué es el valor tasado y añade una frase sobre la diferencia con la media de la provincia."
        self.escribir_aprobaciones([self.decision(est, MADRID, "aprobar", "Perfecta"),
                                    self.decision(est, MALAGA, "cambios", comentario)])
        r = self.ejecutar()
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        # Aprobada -> copiada a listas_para_publicar/ (nada se publica ni se sube)
        self.assertEqual(self.listas(), [MADRID])
        ficha = json.loads((self.tmp / "listas_para_publicar" / MADRID / "ficha.json").read_text(encoding="utf-8"))
        self.assertFalse(ficha["publicado"])
        self.assertEqual(ficha["aprobacion"]["comentario"], "Perfecta")
        self.assertTrue((self.tmp / "listas_para_publicar" / MADRID / "index.html").exists())
        # Cambios -> sale del lote y su tema vuelve a la cola con el comentario
        cola = json.loads((self.tmp / "cola_devuelta.json").read_text(encoding="utf-8"))
        self.assertEqual([c["slug"] for c in cola], [MALAGA])
        self.assertEqual(cola[0]["comentarios_usuario"][0]["comentario"], comentario)
        self.assertEqual(cola[0]["comentarios_usuario"][0]["decision"], "cambios")
        e2 = self.estado()
        self.assertEqual(e2["esperando_ok"], [])
        self.assertEqual(e2["cola"][0]["tema"], cola[0]["tema"])  # la devuelta va la primera de la cola
        self.assertEqual((e2["dashboard"]["aprobadas_por_ti"], e2["dashboard"]["cambios_pedidos"], e2["dashboard"]["rechazadas_por_ti"]), (1, 1, 0))
        self.assertEqual(e2["dashboard"]["listas_para_publicar"], 1)
        self.assertEqual(e2["dashboard"]["creadas"], 2)
        # Idempotente: repetir la pasada no vuelve a aplicar ni duplica el comentario
        # (la siguiente tanda ya recoge el tema devuelto: queda esperando su nuevo texto)
        r = self.ejecutar()
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        e3 = self.estado()
        nueva = [p for p in e3["piezas"] if p["slug"] == MALAGA]
        self.assertEqual(len(nueva), 1)
        self.assertEqual(nueva[0]["estado"], "esperando_redaccion")  # el texto anterior fue el devuelto: hay que reescribir
        self.assertEqual(len(nueva[0]["comentarios_usuario"]), 1)
        self.assertEqual(nueva[0]["comentarios_usuario"][0]["comentario"], comentario)
        # El encargo de redacción lleva LITERALMENTE tu comentario
        encargo = (self.tmp / "encargos" / f"{MALAGA}.md").read_text(encoding="utf-8")
        self.assertIn(comentario, encargo)
        self.assertIn("INSTRUCCIONES OBLIGATORIAS", encargo)
        self.assertEqual(json.loads((self.tmp / "cola_devuelta.json").read_text(encoding="utf-8")), [])
        self.assertEqual(self.listas(), [MADRID])
        self.assertEqual(len(json.loads((self.tmp / "ia_uso.json").read_text())), 1)  # el encargo nuevo cuenta como 1 tarea de IA

    def test_rechazar_tambien_devuelve_el_tema_a_la_cola(self):
        est = self.demo()
        self.escribir_aprobaciones([self.decision(est, MADRID, "rechazar", "No me convence el titular")])
        self.ejecutar("--continuar")
        cola = json.loads((self.tmp / "cola_devuelta.json").read_text(encoding="utf-8"))
        self.assertEqual([(c["slug"], c["comentarios_usuario"][0]["decision"]) for c in cola], [(MADRID, "rechazar")])
        self.assertEqual(self.listas(), [])
        self.assertEqual(self.estado()["dashboard"]["rechazadas_por_ti"], 1)
        self.assertEqual(len(self.estado()["esperando_ok"]), 1)  # la otra sigue esperando

    def test_gana_la_decision_mas_reciente_y_se_ignoran_desconocidas(self):
        est = self.demo()
        self.escribir_aprobaciones([
            self.decision(est, MADRID, "rechazar", "antes", fecha="2026-12-14T18:00:00Z"),
            self.decision(est, MADRID, "aprobar", "despues", fecha="2026-12-14T19:00:00Z"),
            dict(self.decision(est, MALAGA, "aprobar"), lote="1999-01-01_01"),
            dict(self.decision(est, MALAGA, "aprobar"), slug="no-existe"),
        ])
        self.ejecutar("--continuar")
        self.assertEqual(self.listas(), [MADRID])
        self.assertFalse((self.tmp / "cola_devuelta.json").exists())
        self.assertEqual(len(self.estado()["esperando_ok"]), 1)  # Málaga sigue esperando
        self.assertTrue(any("2 decisiones" in t for t in self.avisos("info")))

    def test_sin_decision_no_falla_y_nada_se_empaqueta(self):
        self.demo()
        r = self.ejecutar("--continuar")  # no hay data/aprobaciones.json: es lo normal
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertEqual(self.listas(), [])
        self.assertEqual(len(self.estado()["esperando_ok"]), 2)
        self.assertEqual(self.avisos("error"), [])

    def test_aprobaciones_demo_se_ignoran(self):
        est = self.demo()
        self.escribir_aprobaciones([self.decision(est, MADRID, "aprobar"), self.decision(est, MALAGA, "aprobar")], demo=True)
        r = self.ejecutar("--continuar")
        self.assertEqual(r.returncode, 0)
        self.assertEqual(self.listas(), [])
        self.assertEqual(len(self.estado()["esperando_ok"]), 2)
        self.assertTrue(any("demostración" in t for t in self.avisos("info")))

    def test_aprobaciones_invalidas_dan_error_y_no_hacen_nada(self):
        est = self.demo()
        d = self.decision(est, MADRID, "aprobar")
        (self.tmp / "data").mkdir()
        (self.tmp / "data" / "aprobaciones.json").write_text("{esto no es json", encoding="utf-8")
        self.assertEqual(self.ejecutar("--continuar").returncode, 0)
        self.assertTrue(any("JSON" in t for t in self.avisos("error")))
        self.escribir_aprobaciones([d], version=2)
        self.assertEqual(self.ejecutar("--continuar").returncode, 0)
        self.assertTrue(any("versión desconocida" in t for t in self.avisos("error")))
        self.escribir_aprobaciones([dict(d, decision="publicar")])
        self.ejecutar("--continuar")
        self.assertTrue(any("formato inválido" in t for t in self.avisos("error")))
        self.assertEqual(self.listas(), [])
        self.assertEqual(len(self.estado()["esperando_ok"]), 2)


@SIN_E2E
@SIN_E2E
class AprobacionAutomatica(EspacioDePrueba, unittest.TestCase):
    def test_lo_que_supera_calidad_se_empaqueta_salvo_decision_tuya(self):
        (self.tmp / "config.json").write_text(cfg_prueba(aprobacion="semaforo"), encoding="utf-8")
        datos = self.tmp / "data"
        datos.mkdir(exist_ok=True)
        (datos / "aprobaciones.json").write_text(json.dumps({"version": 1, "generado": "2026-12-14T10:00:00Z", "decisiones": [
            {"id": "x", "slug": MALAGA, "lote": "2026-12-14_01", "titulo": "t", "decision": "cambios",
             "comentario": "Más contexto", "fecha": "2026-12-14T10:00:00Z"}]}), encoding="utf-8")
        self.demo()
        listas = self.tmp / "listas_para_publicar"
        self.assertTrue((listas / MADRID / "index.html").exists())
        self.assertFalse((listas / MALAGA).exists())  # tu decisión manda sobre la automática
        ficha = json.loads((listas / MADRID / "ficha.json").read_text(encoding="utf-8"))
        self.assertEqual(ficha["aprobacion"]["por"], "robot")
        self.assertEqual(ficha["semaforo"], "verde")


class Dashboard(EspacioDePrueba, unittest.TestCase):
    @SIN_E2E  # ejecuta la demo completa (control de calidad incluido)
    def test_publicadas_y_visitas_desde_csv_con_filas_invalidas(self):
        self.demo()
        (self.tmp / "data").mkdir(exist_ok=True)
        url = f"https://ejemplo.es/vivienda/{MADRID}/"
        (self.tmp / "data" / "publicadas.csv").write_text(
            "slug,url,fecha_publicacion\n"
            f"{MADRID},{url},2026-12-10\n"
            f"{MALAGA},http://ejemplo.es/{MALAGA}/,2026-12-11\n"  # http: inválida
            "otro,https://ejemplo.es/otro/,10/12/2026\n", encoding="utf-8")  # fecha mal formada
        (self.tmp / "data" / "visitas.csv").write_text(
            "fecha,url_o_slug,visitas,origen\n"
            f"2026-12-12,{MADRID},10,search_console\n"
            f"2026-12-13,{url},5,alojamiento\n"            # misma página por URL
            f"2026-11-01,{MADRID},100,search_console\n"    # fuera de los últimos 30 días
            "2026-12-13,https://otra.es/x/,7,search_console\n"
            "13/12/2026,x,3,a\n"                           # fecha mal
            f"2026-12-13,{MADRID},-4,a\n"                  # negativa
            f"2026-12-13,{MADRID},dos,a\n"                 # no entera
            "2026-12-13,http://otra.es/y/,9,a\n",             # http
            encoding="utf-8")
        self.assertEqual(self.ejecutar("--estado").returncode, 0)
        est = self.estado()
        d = est["dashboard"]
        self.assertEqual(d["publicadas"], 1)
        self.assertEqual((d["visitas_total"], d["visitas_30d"]), (122, 22))
        self.assertEqual(d["por_categoria"]["vivienda"], {"creadas": 2, "publicadas": 1, "visitas": 115})
        self.assertEqual(d["por_categoria"]["pensiones"], {"creadas": 0, "publicadas": 0, "visitas": 0})
        self.assertEqual(d["serie_visitas"], [{"fecha": "2026-11-01", "visitas": 100}, {"fecha": "2026-12-12", "visitas": 10},
                                              {"fecha": "2026-12-13", "visitas": 12}])
        self.assertEqual(d["top_paginas"][0], {"slug": MADRID, "titulo": "Precio de la vivienda en Madrid (2026): m² y calculadora",
                                               "url": url, "visitas": 115})
        self.assertEqual(d["top_paginas"][1]["visitas"], 7)
        self.assertIn("sin cookies", d["fuente_visitas"].lower())
        errores = self.avisos("error")
        self.assertEqual(len(errores), 6, errores)
        for texto, linea in (("publicadas.csv línea 3", "https"), ("publicadas.csv línea 4", "fecha"), ("visitas.csv línea 6", "fecha"),
                             ("visitas.csv línea 7", "entero"), ("visitas.csv línea 8", "entero"), ("visitas.csv línea 9", "https")):
            self.assertTrue(any(texto in e and linea in e for e in errores), (texto, errores))
        # Corregir el CSV hace desaparecer los avisos (no se acumulan)
        (self.tmp / "data" / "visitas.csv").write_text("fecha,url_o_slug,visitas,origen\n", encoding="utf-8")
        self.ejecutar("--estado")
        self.assertEqual(len(self.avisos("error")), 2)
        self.assertEqual(self.estado()["dashboard"]["visitas_total"], 0)

    def test_sin_csv_todo_a_cero(self):
        self.ejecutar("--estado")
        d = self.estado()["dashboard"]
        self.assertEqual((d["publicadas"], d["visitas_total"], d["visitas_30d"], d["top_paginas"], d["serie_visitas"]), (0, 0, 0, [], []))


if __name__ == "__main__":
    unittest.main()


class PruebaQA(unittest.TestCase):
    """Páginas estropeadas a propósito: el robot debe dar el semáforo esperado en todos los casos."""

    def test_prueba_qa_todo_correcto(self):
        r = subprocess.run([sys.executable, str(RAIZ / "scripts" / "prueba_qa.py")], capture_output=True, text=True, cwd=RAIZ,
                           env=dict(os.environ, FABRICA_SIN_E2E="1"))
        self.assertEqual(r.returncode, 0, r.stdout[-2000:] + r.stderr[-2000:])
        self.assertIn("TODO CORRECTO", r.stdout)
