import unittest
import json
from decimal import Decimal
from calculator import calculate, benchmark, HERE

class TestEstimator(unittest.TestCase):
    def setUp(self):
        self.s = json.loads((HERE / "scenario.json").read_text(encoding="utf-8"))

    def test_sample(self):
        r = calculate(self.s)
        self.assertEqual(Decimal(r["sefa_tco2e_per_t"]), Decimal("0.088725"))
        self.assertEqual(Decimal(r["illustrative_cost_eur"]), Decimal("20902"))

    def test_column_difference(self):
        self.assertEqual(benchmark("76042100", "K", 2026, "a"), Decimal("0.060"))
        self.assertEqual(benchmark("76042100", "K", 2026, "b"), Decimal("1.493"))

    def test_unknown_route(self):
        with self.assertRaises(ValueError):
            calculate(dict(self.s, route="X"))

    def test_year(self):
        with self.assertRaises(ValueError):
            calculate(dict(self.s, import_year=2027))

    def test_missing_inputs(self):
        with self.assertRaises(KeyError):
            calculate({k:v for k,v in self.s.items() if k!="mass_t"})

    def test_nonfinite(self):
        for bad in ("NaN", "Infinity", "-1", "0"):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                calculate(dict(self.s, mass_t=bad))

    def test_complex_evidence(self):
        with self.assertRaises(ValueError):
            calculate(dict(self.s, method="SUPPLIED_SEFA", sefa_tco2e_per_t="1"))
        r=calculate(dict(self.s, method="SUPPLIED_SEFA", sefa_tco2e_per_t="1", sefa_evidence="synthetic demonstration"))
        self.assertEqual(Decimal(r["illustrative_cost_eur"]), Decimal(0))

    def test_actual_factor(self):
        with self.assertRaises(ValueError):
            calculate(dict(self.s, cbam_factor="0.025"))

if __name__ == "__main__":
    unittest.main()
