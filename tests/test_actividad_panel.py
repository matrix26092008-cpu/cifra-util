"""Actividad real de las últimas 24 h que alimenta la animación del panel (estado_panel.calcular_actividad)
y la tarjeta «Visitas por país»."""
import datetime as dt
import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
for d in ("scripts", "fabrica/lib", "fabrica"):
    sys.path.insert(0, str(RAIZ / d))

import estado_panel as EP  # noqa: E402

AHORA = dt.datetime(2026, 12, 16, 12, 0, tzinfo=dt.timezone.utc)


def pieza(fecha_qc, cat="calculadoras"):
    return {"fecha": fecha_qc[:10], "fecha_qc": fecha_qc, "categoria": cat, "titulo": "T " + fecha_qc, "slug": "s"}


class Actividad(unittest.TestCase):
    def calc(self, reg=(), pubs=(), aprob=(), man=None, curso=None, esperan=0):
        return EP.calcular_actividad(list(reg), list(pubs), list(aprob), man or {}, curso or {}, esperan, AHORA, "2026-12-16")

    def test_sin_actividad(self):
        a = self.calc()
        self.assertEqual((a["producidas_hoy"], a["producidas_24h"], a["publicadas_hoy"], a["descargas_24h"]), (0, 0, 0, 0))
        self.assertIsNone(a["ultima_actividad"])

    def test_ventana_24h(self):
        a = self.calc(reg=[pieza("2026-12-16T11:00:00Z"), pieza("2026-12-15T13:00:00Z"), pieza("2026-12-15T11:00:00Z", "vivienda")])
        self.assertEqual(a["producidas_24h"], 2)           # la de hace 25 h no cuenta
        self.assertEqual(a["producidas_hoy"], 1)
        self.assertEqual(a["producidas_24h_por_categoria"], {"calculadoras": 2})
        self.assertEqual(a["ultima_actividad"], "2026-12-16T11:00:00Z")

    def test_publicadas_aprobadas_descargas_y_en_curso(self):
        pubs = [{"fecha_publicacion": "2026-12-16"}] * 3 + [{"fecha_publicacion": "2026-12-10"}]
        aprob = [{"fecha": "2026-12-16T09:00:00Z", "decision": "aprobar"}, {"fecha": "2026-12-14T09:00:00Z", "decision": "aprobar"}]
        man = {"a.xls": {"fecha_descarga": "2026-12-16T01:00:00Z"}, "b.xls": {"fecha_descarga": "2026-12-10T01:00:00Z"}}
        a = self.calc(pubs=pubs, aprob=aprob, man=man, curso={"calculadoras_nuevas": 2}, esperan=5)
        self.assertEqual((a["publicadas_hoy"], a["aprobadas_24h"], a["descargas_24h"], a["esperan_ok"]), (3, 1, 1, 5))
        self.assertEqual(a["en_curso"]["calculadoras_nuevas"], 2)

    def test_futuro_no_cuenta_como_ultima_actividad(self):
        a = self.calc(reg=[pieza("2026-12-16T11:00:00Z"), pieza("2026-12-17T11:00:00Z")])
        self.assertEqual(a["ultima_actividad"], "2026-12-16T11:00:00Z")


class DestinoPais(unittest.TestCase):
    def test_producidas_por_idioma_solo_24h(self):
        r = [dict(pieza("2026-12-16T10:00:00Z"), idioma="fr"), dict(pieza("2026-12-16T09:00:00Z"), idioma="fr"),
             dict(pieza("2026-12-16T08:00:00Z"), idioma="en-us"), pieza("2026-12-16T07:00:00Z"),
             dict(pieza("2026-12-10T07:00:00Z"), idioma="de")]
        a = EP.calcular_actividad(r, [], [], {}, {}, 0, AHORA, "2026-12-16")
        self.assertEqual(a["producidas_24h_por_idioma"], {"fr": 2, "en-us": 1, "es": 1})

    def test_idioma_por_prefijo_de_url(self):
        self.assertEqual(EP.loc_de_ruta("https://x.es/fr/precio/"), "fr")
        self.assertEqual(EP.loc_de_ruta("/en-us/home/"), "en-us")
        self.assertEqual(EP.loc_de_ruta("/calculadoras/irpf/"), "es")


class Incineradas(unittest.TestCase):
    def test_suma_aprobador_y_rojas_sin_duplicar_y_solo_24h(self):
        inf = {"incineradas": [
            {"slug": "a", "titulo": "Pagina A", "motivos": ["sin fuente", "cifra rara"], "fecha": "2026-12-16T10:00:00Z"},
            {"slug": "vieja", "titulo": "Vieja", "motivos": ["x"], "fecha": "2026-12-14T10:00:00Z"},   # hace más de 24 h
        ]}
        roj = [{"slug": "a", "titulo": "Pagina A", "motivo": "dup", "fecha": "2026-12-16T11:00:00Z"},   # ya contada
               {"slug": "b", "titulo": "Pagina B", "motivo": "similitud 0,9", "fecha": "2026-12-16T11:30:00Z"},
               {"slug": "c", "titulo": "Pagina C", "motivo": None, "fecha": "2026-12-15T09:00:00Z"},   # hace 27 h
               {"slug": "d", "titulo": "Pagina D", "motivo": "m", "fecha": "2026-12-15"}]              # solo día: ayer cuenta
        r = EP.calcular_incineradas(inf, roj, AHORA)
        self.assertEqual(r["incineradas_24h"], 3)
        self.assertEqual([x["slug"] for x in r["incineradas"]], ["b", "a", "d"])      # la más reciente primero
        self.assertEqual(r["incineradas"][1]["motivo"], "sin fuente; cifra rara")
        self.assertEqual(r["incineradas"][0]["origen"], "robot de calidad")

    def test_sin_nada_es_cero_y_va_en_actividad(self):
        self.assertEqual(EP.calcular_incineradas(None, [], AHORA), {"incineradas_24h": 0, "incineradas": []})
        a = EP.calcular_actividad([], [], [], {}, {}, 0, AHORA, "2026-12-16",
                                  EP.calcular_incineradas({"incineradas": [{"slug": "z", "titulo": "Z", "motivos": ["m"], "fecha": "2026-12-16T01:00:00Z"}]}, [], AHORA))
        self.assertEqual(a["incineradas_24h"], 1)
        self.assertEqual(EP.calcular_actividad([], [], [], {}, {}, 0, AHORA, "2026-12-16")["incineradas_24h"], 0)


class Placas(unittest.TestCase):
    INF = {"revisadas": [
        {"slug": "a", "titulo": "A ok", "fecha": "2026-12-16T11:00:00Z", "veredicto": "ok", "motivo": "verde"},
        {"slug": "b", "titulo": "B mala", "fecha": "2026-12-16T11:30:00Z", "veredicto": "incinerada", "motivo": "ámbar: cifra dudosa"},
        {"slug": "vieja", "titulo": "Vieja", "fecha": "2026-12-14T11:30:00Z", "veredicto": "ok", "motivo": ""}], "incineradas": []}
    LOTE = [{"slug": "c", "titulo": "C", "estado": "en_proceso", "idioma": "fr", "pais": "FR", "categoria": "vivienda"},
            {"slug": "d", "titulo": "D", "estado": "pendiente_revision", "idioma": "en-us", "pais": "US", "categoria": "pensiones"},
            {"slug": "a", "titulo": "A ok", "estado": "en_proceso", "idioma": "de", "pais": "DE"}]

    def test_estados_pais_y_marcador(self):
        r = EP.calcular_placas(self.INF, [], self.LOTE, {}, AHORA)
        est = {p["slug"]: p for p in r["placas"]}
        self.assertEqual({k: v["estado"] for k, v in est.items()}, {"d": "inspeccion", "c": "en_cinta", "b": "incinerada", "a": "ok"})
        self.assertEqual(est["c"]["pais"], "FR")
        self.assertEqual(est["a"]["idioma"], "de")                  # el idioma sale de la pieza real
        self.assertEqual(est["b"]["motivo"], "ámbar: cifra dudosa")
        self.assertTrue(est["d"]["verificacion_oficial"])           # pensiones: única excepción
        self.assertNotIn("verificacion_oficial", est["c"])
        self.assertEqual(r["robot"], {"ok_24h": 1, "incineradas_24h": 1, "en_espera": False})   # la de hace 2 días no cuenta

    def test_en_espera_sin_veredictos_y_tope(self):
        lote = [{"slug": f"s{i}", "titulo": f"T{i}", "estado": "en_proceso", "idioma": "fr"} for i in range(100)]
        r = EP.calcular_placas({"revisadas": []}, [], lote, {}, AHORA)
        self.assertTrue(r["robot"]["en_espera"])
        self.assertEqual(len(r["placas"]), EP.MAX_PLACAS)          # sin veredictos, la cinta llena el cupo
        inf = {"revisadas": [{"slug": f"r{i}", "titulo": "R", "fecha": f"2026-12-16T{i % 12:02d}:00:00Z", "veredicto": "ok"} for i in range(80)]}
        r = EP.calcular_placas(inf, [], lote, {}, AHORA)
        self.assertEqual(len(r["placas"]), EP.MAX_PLACAS)
        self.assertEqual(r["placas"][0]["estado"], "en_cinta")

    def test_reconstruye_desde_aprobaciones_si_revisadas_vacio(self):
        ap = [{"slug": "x", "titulo": "X", "decision": "aprobar", "fecha": "2026-12-16T10:00:00Z", "comentario": "Robot aprobador: verde, sin fallos"},
              {"slug": "y", "titulo": "Y", "decision": "rechazar", "fecha": "2026-12-16T10:30:00Z", "comentario": "Robot aprobador: ámbar, a la incineradora"},
              {"slug": "z", "titulo": "Z", "decision": "aprobar", "fecha": "2026-12-16T10:40:00Z", "comentario": "Aprobada por el titular"}]
        r = EP.calcular_placas({"revisadas": []}, ap, [], {"x": "it"}, AHORA)
        self.assertEqual([(p["slug"], p["estado"]) for p in r["placas"]], [("y", "incinerada"), ("x", "ok")])
        self.assertEqual(r["placas"][1]["idioma"], "it")
        self.assertEqual((r["robot"]["ok_24h"], r["robot"]["incineradas_24h"]), (1, 1))


class Reparto(unittest.TestCase):
    def test_vehiculo_segun_volumen(self):
        casos = [(0, "moto", 1), (10, "moto", 1), (11, "furgoneta", 1), (100, "furgoneta", 1), (101, "camion", 1), (500, "camion", 1),
                 (501, "trailer", 1), (1500, "trailer", 2), (2500, "trailer", 3), (90000, "trailer", 4)]
        for n, tipo, k in casos:
            v = EP.vehiculo_reparto(n)
            self.assertEqual((v["tipo"], v["vehiculos"]), (tipo, k), n)
        self.assertEqual(EP.vehiculo_reparto(1500)["por_vehiculo"], 750)

    def test_ultima_publicacion_cuenta_la_tanda_mas_reciente(self):
        pubs = [{"fecha_publicacion": "2026-12-15", "url": "https://x.es/a/"}] * 4 + \
               [{"fecha_publicacion": "2026-12-16", "url": "https://x.es/fr/b/"}] * 3 + [{"fecha_publicacion": "2026-12-16", "url": "https://x.es/c/"}]
        u = EP.ultima_publicacion(pubs, "2026-12-16T10:00:00Z")
        self.assertEqual((u["fecha"], u["n"], u["hora"]), ("2026-12-16", 4, "2026-12-16T10:00:00Z"))
        self.assertEqual(u["por_idioma"], {"fr": 3, "es": 1})
        self.assertEqual(u["vehiculo"]["tipo"], "moto")
        self.assertIsNone(EP.ultima_publicacion([]))
        self.assertEqual([x["idioma"] for x in u["paginas"]], ["fr", "fr", "fr", "es"])

    def test_paginas_reales_y_tope(self):
        pubs = [{"fecha_publicacion": "2026-12-16", "slug": f"web-{i}", "url": "https://x.es/fr/b/" if i % 2 else "https://x.es/c/"}
                for i in range(2500)]
        u = EP.ultima_publicacion(pubs, None, {"web-1": "Título uno"})
        self.assertEqual(u["n"], 2500)
        self.assertEqual(len(u["paginas"]), EP.MAX_PAGINAS_REPARTO)
        self.assertEqual(u["paginas"][1], {"slug": "web-1", "titulo": "Título uno", "idioma": "fr"})
        self.assertEqual(u["paginas"][0]["titulo"], "web-0")

    def test_reparto_js_una_caja_una_web_y_vehiculos_mezclados(self):
        """Réplica del plan del panel (planReparto en index.html): suma de cargas == n, cada caja 1 web, mezcla de tipos."""
        import re
        html = (Path(__file__).resolve().parents[1] / "fabrica" / "index.html").read_text(encoding="utf-8")
        caps = dict(re.findall(r"(moto|furgoneta|camion|trailer):\{[^}]*?cap:(\d+)", html))
        self.assertEqual(set(caps), {"moto", "furgoneta", "camion", "trailer"})
        ciclo = re.search(r"var REP_CICLO=\[([^\]]+)\]", html).group(1).replace("'", "").split(",")
        for n in (1, 7, 37, 300, 2500):
            quedan, cargas, tipos, i = n, [], set(), 0
            while quedan > 0:
                t = ciclo[i % len(ciclo)]
                c = min(quedan, int(caps[t]) if t != "moto" else 1 + i % 2)
                cargas.append(c); tipos.add(t); quedan -= c; i += 1
            self.assertEqual(sum(cargas), n)
            self.assertTrue(all(c >= 1 for c in cargas))
        self.assertGreaterEqual(len(tipos), 4)


class PlanProduccion(unittest.TestCase):
    PLAN = {"regla": "r", "visitas_7d": 30, "paginas_publicadas": 9, "estilos": [
        {"estilo": "calc:hipoteca", "paginas": 5, "visitas_7d": 20, "visitas_por_pagina": 4.0, "crece": True, "reparto_pct": 70.0},
        {"estilo": "vivienda_provincia", "paginas": 50, "visitas_7d": 25, "visitas_por_pagina": 0.5, "crece": False, "reparto_pct": 10.0},
        {"estilo": "calc:imc", "paginas": 1, "visitas_7d": 5, "visitas_por_pagina": 5.0, "crece": False, "reparto_pct": 20.0}],
        "idiomas": [{"idioma": "fr", "visitas_7d": 3, "paginas": 1, "lectores_por_pagina": 3.0}], "acciones": [{"tipo": "cola"}]}

    def test_ordena_por_visitas_por_pagina_no_por_total(self):
        r = EP.resumen_plan(self.PLAN)
        self.assertEqual([e["estilo"] for e in r["estilos"]], ["imc", "hipoteca", "vivienda_provincia"])
        self.assertFalse(r["sin_visitas"])
        self.assertTrue(r["estilos"][1]["crece"] and r["estilos"][1]["calculadora"] and not r["estilos"][2]["calculadora"])
        self.assertEqual(r["idiomas"][0]["idioma"], "fr")

    def test_sin_visitas_o_sin_plan(self):
        self.assertTrue(EP.resumen_plan({"visitas_7d": 0, "estilos": [{"estilo": "calc:a", "paginas": 1}]})["sin_visitas"])
        self.assertEqual(EP.resumen_plan(None)["estilos"], [])

    def test_visitas_paises_incluye_plan(self):
        self.assertIn("estilos", EP.visitas_paises(dt.date(2026, 12, 16))["plan"])

    def test_paleta_unica_coincide_con_el_panel(self):
        html = (RAIZ / "fabrica" / "index.html").read_text(encoding="utf-8")
        for idi, v in EP.PALETA_PAIS.items():
            self.assertIn(f"'{idi}':'{v['color']}'" if "-" in idi else f"{idi}:'{v['color']}'", html)
        self.assertEqual(len({v["color"] for v in EP.PALETA_PAIS.values()}), 6)


class VisitasPaises(unittest.TestCase):
    def test_estructura_sin_datos_o_con_ellos(self):
        v = EP.visitas_paises(dt.date(2026, 12, 16))
        self.assertEqual(v["hasta"], "2026-12-16")
        self.assertEqual(v["desde"], "2026-12-10")
        self.assertEqual(v["hay_datos"], v["total_7d"] > 0)
        self.assertEqual(EP.NOMBRES_PAIS["XX"], "Desconocido")


if __name__ == "__main__":
    unittest.main()
