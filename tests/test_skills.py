"""Run with python -m unittest discover -s tests from the repository root."""

from collections import Counter
from contextlib import redirect_stdout
import io
import json
import math
from pathlib import Path
import random
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import wss  # noqa: E402  (local checkout, also when launched from tests/)

CASES = wss.load(ROOT / "tests" / "cases.json")


def cli(*args, stdin=None):
    return subprocess.run(
        [sys.executable, "-I", "-S", *map(str, args)],
        capture_output=True,
        input=stdin,
        encoding="utf-8",
        timeout=20,
    )


class Skills(unittest.TestCase):
    def compare(self, actual, expected):
        if type(expected) in (float, int):
            self.assertIn(type(actual), (float, int))
            self.assertTrue(
                math.isclose(actual, expected, rel_tol=1e-8, abs_tol=1e-8),
                f"{actual} versus {expected}",
            )
        elif isinstance(expected, list):
            self.assertEqual(len(actual), len(expected))
            for x, y in zip(actual, expected):
                self.compare(x, y)
        elif isinstance(expected, dict):
            for k, value in expected.items():
                self.assertIn(k, actual)
                self.compare(actual[k], value)
        else:
            self.assertEqual(actual, expected)


def example_test(name):
    def check(self):
        sample = wss.demo(name)
        expected = CASES[name]["expected"]
        self.assertTrue(expected)
        self.compare(sample["result"], expected)
        json.dumps(sample, allow_nan=False)
        self.assertEqual(sample["result"], wss.demo(name)["result"])

    return check


def invalid_test(name):
    def check(self):
        calc = wss.calculator(name)
        bad = CASES[name]["invalid"]
        data = wss.load(wss.folder(name) / "examples/input.json")
        self.assertEqual(set(data), set(bad))
        with self.assertRaises(ValueError):
            calc(bad)
        for k in data:
            with self.subTest(field=k):
                with self.assertRaises(ValueError):
                    calc({f: v for f, v in data.items() if f != k})
        for malformed in (None, {}, "wrong", {**data, "unknown_key": True}):
            with self.assertRaises(ValueError):
                calc(malformed)

    return check


def variation_test(name):
    def check(self):
        sample = wss.demo(name)
        change = CASES[name]["variation"]
        obj = sample["inputs"]
        for key in change["path"][:-1]:
            obj = obj[key]
        obj[change["path"][-1]] = change["value"]
        modified = wss.calculator(name)(sample["inputs"])
        json.dumps(modified, allow_nan=False)
        self.assertNotEqual(sample["result"], modified)

    return check


for name in wss.CATALOG:
    setattr(Skills, "test_variation_" + name.replace("-", "_"), variation_test(name))
    setattr(Skills, "test_example_" + name.replace("-", "_"), example_test(name))
    setattr(Skills, "test_invalid_" + name.replace("-", "_"), invalid_test(name))


class Integration(unittest.TestCase):
    def test_files_and_catalog(self):
        self.assertEqual(len(wss.CATALOG), 100)
        self.assertEqual(set(wss.CATALOG), set(CASES))
        counts = Counter(i["category"] for i in wss.CATALOG.values())
        self.assertEqual([counts[k] for k in wss.GROUPS], [20, 15, 15, 10, 10, 10, 10, 10])
        self.assertEqual({p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md")}, set(CASES))
        index = (ROOT / "CATALOG.md").read_text(encoding="utf-8")
        for name, info in wss.CATALOG.items():
            folder = wss.folder(name)
            self.assertIn(f"(skills/{name}/SKILL.md)", index)
            for file in wss.FILES:
                self.assertTrue((folder / file).is_file())
            doc = (folder / "SKILL.md").read_text(encoding="utf-8")
            front = doc.split("---\n")[1].strip().splitlines()
            self.assertEqual(front[0], "name: " + name)
            self.assertEqual(
                json.loads(front[1].removeprefix("description: ")), info["description"]
            )
            self.assertIn("scripts/run.py", doc)
            self.assertIn("examples/input.json", doc)

    def test_reject_outside_catalog(self):
        for malicious in ["../wss", "", "bad/name", "prices", None, {}]:
            with self.assertRaises(ValueError):
                wss.folder(malicious)

    def test_cli_errors_are_actionable(self):
        for raw in [
            '{"equity":[100,90],"equity":[1,2]}',
            '{"equity":[100,NaN]}',
            '{"equity":[0,1]}',
            '{"equity":[100,1e999]}',
            '{"equity":[true, 2]}',
        ]:
            result = cli(ROOT / "wss.py", "run", "max-drawdown", "-", stdin=raw)
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse(result.stdout)
            self.assertIn("error:", result.stderr)
            self.assertNotIn("Traceback", result.stderr)

    def test_installer_preflight_and_no_overwrite(self):
        with tempfile.TemporaryDirectory() as temp, redirect_stdout(io.StringIO()):
            root = Path(temp)
            group = ["max-drawdown", "dcf-valuation"]
            wss.install("claude", root, group, True)
            self.assertFalse((root / ".claude").exists())
            wss.install("claude", root, [group[0]], False)
            wss.install("claude", root, [group[0]], False)
            base = root / ".claude/skills"
            changed = base / group[0] / "SKILL.md"
            changed.write_text("local edit", encoding="utf-8")
            with self.assertRaises(ValueError):
                wss.install("claude", root, group, False)
            self.assertEqual(changed.read_text(), "local edit")
            self.assertFalse((base / group[1]).exists())

    def test_isolated_script(self):
        with tempfile.TemporaryDirectory() as temp, redirect_stdout(io.StringIO()):
            root = Path(temp)
            wss.install("codex", root, ["max-drawdown"], False)
            script = root / ".agents/skills/max-drawdown/scripts/run.py"
            result = cli(script, "-", stdin='{"equity":[12,18,9,19]}')
            self.assertEqual(result.returncode, 0, result.stderr)
            data = json.loads(result.stdout)
            self.assertAlmostEqual(data["max_drawdown"], 0.5)
            self.assertEqual(data["recovered_index"], 3)

    def test_historical_filing(self):
        results = {
            j["skill"]: j["result"]
            for j in wss.batch(wss.load(ROOT / "examples/apple-fy2024.json"))
        }
        self.assertEqual(len(results), 6)
        self.assertEqual(results["operating-profit-bridge"]["operating_profit"], [114301, 123216])
        self.assertAlmostEqual(results["segment-growth"]["consolidated_growth"], 7750 / 383285)
        self.assertAlmostEqual(results["dupont-roe"]["roe"], 93736 / 59548)
        self.assertEqual([round(x, 2) for x in results["eps-bridge"]["eps"]], [6.16, 6.11])
        self.assertEqual(results["balance-sheet-check"]["unexplained_assets"], 0)
        self.assertEqual(results["cash-flow-reconciliation"]["unexplained_change"], 0)

    def test_market_csv(self):
        path = ROOT / "examples/prices.csv"
        out = wss.price_report(path, 3, 252, 10)
        trend = out["trend_backtest"]
        self.assertEqual(trend["round_trips"], 2)
        self.assertAlmostEqual((1 + trend["gross_return"]) * 0.999**4, 1 + trend["net_return"])
        self.assertAlmostEqual(out["underlying_drawdown"]["max_drawdown"], 1 - 99 / 111)
        self.assertAlmostEqual(out["underlying_session_attribution"]["total_return"], 0.16)
        with tempfile.TemporaryDirectory() as temp:
            for rows in [
                "2024-01-01,1,3\n" * 4,
                "2024-02-31,1,1\n",
                "2024-01-01,-1,1\n",
                "2024-01-01,nan,1\n",
            ]:
                malformed = Path(temp) / "invalid.csv"
                malformed.write_text("timestamp,open,close\n" + rows)
                with self.assertRaises(ValueError):
                    wss.price_report(malformed, 3, 252, 10)


class Invariants(unittest.TestCase):
    def test_flat_portfolio_roundoff(self):
        with self.assertRaises(ValueError):
            wss.calculator("risk-contribution")(
                {
                    "weights": [0.4, 0.6],
                    "returns": [[0.01, 0.01], [0.04, -0.01], [-0.02, 0.03], [0.07, -0.03]],
                    "periods_per_year": 12,
                }
            )

    def test_publication_time_is_strict(self):
        r = wss.calculator("point-in-time-join")(
            {
                "release_times": [10, 20],
                "values": [1, 2],
                "decision_times": [10, 11, 20, 21],
                "max_age": 50,
            }
        )
        self.assertEqual(r["aligned_values"], [None, 1, 1, 2])

    def test_revision_cutoff(self):
        d = wss.demo("sec-facts")["inputs"]
        d["as_of"] = "2025-04-02"
        result = wss.calculator("sec-facts")(d)
        self.assertEqual(result["value"], 830)
        self.assertEqual(result["change_since_first"], 30)

    def test_new_data_changes_results(self):
        for key in ("capital", "exposures", "loan", "strike", "shares", "window"):
            self.assertTrue(any(key in case["invalid"] for case in CASES.values()))
        a = wss.calculator("dcf-valuation")
        out = a(
            dict(
                fcff=[40, 44, 49, 52, 54], wacc=0.095, terminal_growth=0.03, net_debt=80, shares=25
            )
        )
        self.assertAlmostEqual(out["per_share"], 25.78315, places=4)
        self.assertGreater(out["per_share"], out["per_share_wacc_plus_100bps"])

    def test_distribution_and_cash_flow(self):
        r = wss.calculator("time-weighted-return")(
            {"initial": 2000, "end_flows": [500, -100], "ending_values": [2520, 2350]}
        )
        self.assertEqual(r["investment_gain"], -50)
        self.assertAlmostEqual(r["time_weighted_return"], 1.01 * 2450 / 2520 - 1)

    def test_randomized_reconciliations(self):
        rng = random.Random(42)
        pool, option, dcf, brinson, risk = [
            wss.calculator(name)
            for name in (
                "crypto-pool-swap",
                "option-greeks",
                "dcf-valuation",
                "performance-attribution",
                "risk-contribution",
            )
        ]
        for _ in range(100):
            x, y = [rng.uniform(1, 2000) for _ in range(2)]
            after = pool(dict(reserve_in=x, reserve_out=y, amount_in=x / 3, fee_bps=0))
            self.assertAlmostEqual(
                after["post_reserve_in"] * after["post_reserve_out"], x * y, places=6
            )
            inputs = dict(spot=x, strike=y, volatility=0.4, years=2, rate=0.05, dividend_yield=0.02)
            call, put = [option(dict(inputs, kind=k)) for k in ("call", "put")]
            self.assertAlmostEqual(
                call["price"] - put["price"], x * math.exp(-0.04) - y * math.exp(-0.1)
            )
            flows = [rng.uniform(1, 100) for _ in range(5)]
            price = dcf(dict(fcff=flows, wacc=0.1, terminal_growth=0.02, net_debt=50, shares=12))
            pv = flows[-1] * 1.02 / 0.08
            for f in reversed(flows):
                pv = (pv + f) / 1.1
            self.assertAlmostEqual(price["enterprise_value"], pv)
            v = rng.random()
            weights = [v, 1 - v]
            panel = [[rng.uniform(-0.2, 0.2), rng.uniform(-0.2, 0.2)] for _ in range(8)]
            a = brinson(
                dict(
                    weights=weights,
                    benchmark_weights=[0.3, 0.7],
                    returns=panel[0],
                    benchmark_returns=panel[1],
                )
            )
            self.assertAlmostEqual(a["excess"], a["allocation"] + a["interaction"] + a["selection"])
            rc = risk(dict(weights=weights, returns=panel, periods_per_year=12))
            self.assertAlmostEqual(sum(rc["vol_contributions"]), rc["annual_volatility"])


if __name__ == "__main__":
    unittest.main()
