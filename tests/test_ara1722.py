import json, os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from hydration_planner.core import analyze, chart_svg, demo_input, sweat_rate_l_h
from hydration_planner.web import PAGE
ROOT = os.path.join(os.path.dirname(__file__), "..")

class TestHydration(unittest.TestCase):
    def test_demo_math(self):
        r = analyze(demo_input())
        self.assertEqual(r["sweat_rate_l_h"], 1.364)
        self.assertEqual(r["sweat_loss_l"], 2.73)
        self.assertEqual(r["during_l"], 1.6)
        self.assertEqual(r["bottles_750ml"], 3)
        self.assertEqual(r["pre_ml"], 350)
        self.assertEqual(r["sip_ml"], 200)
        self.assertAlmostEqual(r["deficit_pct"], 1.61, places=2)
        self.assertEqual(r["warning"], "ok")
        self.assertEqual(len(r["timeline"]), 8)
        self.assertEqual(r["timeline"][-1]["cumulative_ml"], 1600)
    def test_rate_model(self):
        self.assertEqual(sweat_rate_l_h("easy", 20), 0.5)
        self.assertGreater(sweat_rate_l_h("hard", 35), sweat_rate_l_h("hard", 20))
        self.assertEqual(sweat_rate_l_h("hard", 35, measured=1.0), 1.0)
        with self.assertRaises(ValueError): sweat_rate_l_h("extreme", 20)
    def test_intake_cap_and_short_session(self):
        hot = analyze({"mass_kg": 60, "duration_min": 240, "temp_c": 38, "intensity": "hard"})
        self.assertLessEqual(hot["intake_rate_l_h"], 0.8)
        self.assertEqual(hot["warning"], "deficit")
        short = analyze({"mass_kg": 70, "duration_min": 30, "temp_c": 22, "intensity": "moderate"})
        self.assertLessEqual(short["intake_rate_l_h"], 0.4)
    def test_warnings(self):
        heat = analyze({"mass_kg": 90, "duration_min": 60, "temp_c": 33, "intensity": "easy"})
        self.assertEqual(heat["warning"], "heat")
        long = analyze({"mass_kg": 90, "duration_min": 180, "temp_c": 18, "intensity": "easy"})
        self.assertEqual(long["warning"], "long")
    def test_errors(self):
        for bad in [{"mass_kg": 10}, {"duration_min": 5}, {"temp_c": 60},
                    {"intensity": "wild"}, {"sodium_mg_l": 50}, "nope"]:
            with self.assertRaises((ValueError, TypeError, AttributeError)):
                analyze(bad)
    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo/sessao.json"), encoding="utf-8") as fh:
            self.assertEqual(analyze(json.load(fh))["bottles_750ml"], 3)

    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(), chart_svg())
        self.assertIn("<svg", chart_svg())
    def test_trilingual_page(self):
        for needle in ['"en":', '"pt":', '"es":', "localStorage", "ara1722-lang",
                       'data-lang="en"', 'data-lang="pt"', 'data-lang="es"']:
            self.assertIn(needle, PAGE)
        import json as _j, re as _re
        start = PAGE.index("const I18N = ") + len("const I18N = ")
        d, _ = _j.JSONDecoder().raw_decode(PAGE[start:])
        self.assertEqual(set(d["en"]), set(d["pt"]))
        self.assertEqual(set(d["en"]), set(d["es"]))
        self.assertGreater(len(d["en"]), 20)
    def test_readmes(self):
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ["README.pt-BR.md", "README.es.md", "assets/demo.gif", "assets/print.png"]:
                self.assertIn(link, txt, f)

if __name__ == "__main__":
    unittest.main()
