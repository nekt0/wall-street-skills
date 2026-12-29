"""Keep the README's published scenarios aligned with the sample calculators."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import wss  # noqa: E402


class Walkthroughs(unittest.TestCase):
    def test_limit_changes_the_fill(self):
        order = wss.demo("book-sweep")["inputs"]
        sweep = wss.calculator("book-sweep")
        for limit, filled, cash in [
            (99.10, 40, 3960),
            (99.25, 100, 9912),
            (99.50, 150, 14887),
        ]:
            with self.subTest(limit=limit):
                result = sweep({**order, "limit": limit})
                self.assertEqual(result["filled"], filled)
                self.assertEqual(result["unfilled"], 150 - filled)
                self.assertAlmostEqual(result["average"], cash / filled)

    def test_sales_contributions_in_millions(self):
        jobs = wss.load(ROOT / "examples/apple-fy2024.json")
        sales = jobs[0]["input"]["reported"]
        parts = wss.batch(jobs)[0]["result"]["contributions"]
        changes = [round(x * sales[0]) for x in parts]
        self.assertEqual(changes, [-3219, 10969])
        self.assertEqual(sum(changes), sales[1] - sales[0])

    def test_dcf_sensitivity_as_independent_runs(self):
        dcf = wss.calculator("dcf-valuation")
        sample = wss.demo("dcf-valuation")
        for rate, expected, suffix in [
            (0.09, 22.69, "_wacc_minus_100bps"),
            (0.10, 20.00, ""),
            (0.11, 17.80, "_wacc_plus_100bps"),
        ]:
            with self.subTest(rate=rate):
                value = dcf({**sample["inputs"], "wacc": rate})["per_share"]
                self.assertAlmostEqual(value, sample["result"]["per_share" + suffix])
                self.assertEqual(round(value, 2), expected)

    def test_short_position_offsets_loss(self):
        result = wss.demo("stress-test")["result"]
        self.assertEqual(result["position_pnl"], [-500, 200, 60])
        self.assertEqual(result["equity_after"], 9760)
        self.assertAlmostEqual(result["return_on_equity"], -0.024)

    def test_backtest_uses_comparable_net_results(self):
        data = wss.price_report(ROOT / "examples/prices.csv", 3, 252, 10)
        trend = data["trend_backtest"]
        self.assertEqual(trend["bars_scored"], 9)
        self.assertEqual(trend["round_trips"], 2)
        self.assertEqual(round(trend["net_return"] * 100, 2), 6.96)
        self.assertEqual(round(trend["buy_hold_net"] * 100, 2), 9.22)
        self.assertAlmostEqual(trend["buy_hold_net"], (116 / 106) * 0.999**2 - 1)
