import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import logic
from data import MARKET


class LogicTests(unittest.TestCase):
    def test_irrigation(self):
        r = logic.irrigation("Pomidor", 2, 1.2, 36)
        self.assertEqual(r["m3"], 21000)
        self.assertEqual(r["freq"], "har 5–7 kunda")

    def test_fertilizer(self):
        r = logic.fertilizer("Paxta", 2, 5)
        self.assertEqual((r["n"], r["p"], r["k"]), (300, 200, 120))

    def test_diagnose(self):
        names = [n for n, _ in logic.diagnose(["k", "zzz"])]
        self.assertEqual(names, ["Un shudring"])

    def test_revenue(self):
        self.assertEqual(logic.revenue(1000, 5000, 2_000_000), {"total": 5_000_000, "profit": 3_000_000, "roi": 150})
        self.assertEqual(logic.revenue(10, 10, 0)["roi"], 0)

    def test_market_search_and_sort(self):
        items = [list(x) for x in MARKET]
        res = logic.search_market(items, q="pomidor", sort="p1")
        self.assertTrue(res and all("pomidor" in x[0].lower() for x in res))
        self.assertEqual([x[2] for x in res], sorted(x[2] for x in res))
        self.assertTrue(all(x[1] == "Meva" for x in logic.search_market(items, cat="Meva")))


if __name__ == "__main__":
    unittest.main()
