"""IRPF 2025: la fórmula registrada da los resultados de los ejemplos oficiales de la AEAT y las escalas son coherentes."""
import json
import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "fabrica" / "formulas"))
import irpf_cuota_integra as m  # noqa: E402


class IRPF(unittest.TestCase):
    def test_casos_oficiales_registrados(self):
        reg = json.loads((RAIZ / "fabrica" / "formulas_verificadas.json").read_text(encoding="utf-8"))
        f = next(x for x in reg["formulas"] if x["id"] == "irpf_cuota_integra")
        self.assertGreaterEqual(len(f["casos_prueba"]), 5)
        for c in f["casos_prueba"]:
            self.assertAlmostEqual(m.calcular(**c["entrada"]), c["esperado"], places=2, msg=c["origen"])

    def test_escalas_coherentes_tramo_a_tramo(self):
        d = m.datos()
        escalas = {"estatal": d["escala_general"]["estatal"]["tramos"], "ahorro": d["escala_ahorro"]["estatal"]}
        escalas.update({k: v["tramos"] for k, v in d["escala_general"]["autonomicas"].items()})
        self.assertEqual(len(escalas), 2 + 16)
        for nombre, t in escalas.items():
            for a, b in zip(t, t[1:]):
                self.assertAlmostEqual(a["cuota"] + (b["desde"] - a["desde"]) * a["tipo"] / 100, b["cuota"], delta=0.02, msg=nombre)

    def test_reduccion_art20_empalma_sin_saltos(self):
        # base_trabajo(bruto, 0) = bruto − 2.000 − reducción; la reducción es continua en los límites del art. 20
        red = lambda x: x - 2000 - m.base_trabajo(x, 0)  # noqa: E731
        self.assertAlmostEqual(red(14852), 7302, places=2)
        self.assertAlmostEqual(red(17673.52), 2364.34, places=2)
        self.assertAlmostEqual(red(19747.5), 0, places=2)
        self.assertAlmostEqual(red(16000), 7302 - 1.75 * (16000 - 14852), places=2)

    def test_minimo_se_reparte_entre_base_general_y_ahorro(self):
        # art. 56.2: base general 3.000 < mínimo 5.550 → el resto del mínimo (2.550) va a la base del ahorro
        e = m.calcular(operacion="cuota_integra", parte="estatal", ccaa="madrid", base_general=3000, base_ahorro=4000,
                       minimo_estatal=5550, minimo_autonomico=5956.65)
        self.assertAlmostEqual(e, round(4000 * 0.095 - 2550 * 0.095, 2), places=2)

    def test_mayor_de_65_en_baleares(self):
        self.assertEqual(m.minimo("autonomica", "baleares", edad=70), 6105 + 1265)
        self.assertEqual(m.minimo("autonomica", "baleares", edad=80), 6105 + 1265 + 1540)
        self.assertEqual(m.minimo("estatal", "baleares", edad=80), 5550 + 1150 + 1400)


if __name__ == "__main__":
    unittest.main()
