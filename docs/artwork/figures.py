"""Four data figures and the route from a user question to local JSON."""

import json

from cover import PAPER
from draw import MONO, OUT, ROOT, SERIF, calculate, label, mark, panel, run

BG, INK, GREEN, MID, RULE, ORANGE = PAPER


def figure(number, name, scale):
    im, d = panel(1440, 452, BG)
    mark(d, 45, 37, 52, GREEN)
    label(d, 122, 53, number + "   /   " + name, 33, INK, MONO)
    label(d, 1392, 53, scale, 30, GREEN, MONO, "rm")
    d.line((45, 100, 1395, 100), INK, 2)
    return im, d


def bridge():
    job = json.loads((ROOT / "examples/apple-fy2024.json").read_text(encoding="utf8"))[
        0
    ]["input"]
    calc = run("batch", "examples/apple-fy2024.json")[0]["result"]
    prev = job["reported"][0]
    products, services = (round(c * prev) / 1000 for c in calc["contributions"])
    delta = round(prev * calc["consolidated_growth"]) / 1000
    assert abs(delta - products - services) < 1e-9
    im, d = figure("01", "APPLE   /   FY2024", "USD BILLIONS")

    def y(n):
        return 355 - round(n * 18)

    d.line((47, 355, 1393, 355), MID, 2)
    for x, n, start, s, c in [
        (90, services, 0, "Services", GREEN),
        (581, products, services, "Products", ORANGE),
        (1072, delta, 0, "Net change", INK),
    ]:
        top, bottom = sorted([y(start), y(start + n)])
        d.rectangle((x, top, x + 278, bottom), c)
        label(d, x + 139, top + 30, f"{n:+.3f}".replace("-", "−"), 42, BG, 650, "mm")
        label(d, x + 139, 406, s, 42, INK, 530, "mm")
        if x < 1070:
            for j in range(x + 278, x + 490, 16):
                d.line((j, y(start + n), j + 8, y(start + n)), INK, 2)
    im.save(OUT / "apple.png", optimize=True)


def dcf():
    sample = calculate("dcf-valuation")
    base = sample["inputs"]["wacc"] * 100
    r = sample["result"]
    keys = ["per_share_wacc_minus_100bps", "per_share", "per_share_wacc_plus_100bps"]
    im, d = figure("02", "DISCOUNT RATE", "VALUE PER SHARE")
    for i, k in enumerate(keys):
        x = 230 + i * 490
        if i:
            d.line((x - 245, 151, x - 245, 398), MID, 2)
        label(d, x, 172, f"{base + i - 1:.0f}% WACC", 40, INK, MONO, "mm")
        label(d, x, 284, f"{r[k]:.2f}", 109, GREEN if i == 1 else INK, SERIF, "mm")
        d.line((x - 161, 387, x + 161, 387), RULE, 15)
        d.line((x - 161, 387, x - 161 + 322 * r[k] / 25, 387), GREEN, 15)
    im.save(OUT / "dcf.png", optimize=True)


def stress():
    data = calculate("stress-test")
    r = data["result"]
    im, d = figure("03", "PORTFOLIO SHOCK", "P&L   /   USD")
    d.line((953, 123, 953, 432), MID, 2)
    for i, v in enumerate(r["position_pnl"] + [r["pnl"]]):
        x = 953
        y = 160 + i * 79
        name = (
            "Net P&L"
            if i == 3
            else f"{'Short' if data['inputs']['exposures'][i] < 0 else 'Long'} {i + 1}"
        )
        label(d, 50, y, name, 42, INK, 620 if i == 3 else 500)
        c = INK if i == 3 else GREEN if v > 0 else ORANGE
        d.line((x, y, x + v, y), c, 36)
        label(
            d,
            x + v + (20 if v > 0 else -20),
            y,
            f"{v:+,.0f}".replace("-", "−"),
            42,
            c,
            MONO,
            "lm" if v > 0 else "rm",
        )
    im.save(OUT / "stress.png", optimize=True)


def prices():
    data = run(
        "prices",
        "examples/prices.csv",
        "--window",
        "3",
        "--periods-per-year",
        "252",
        "--fee-bps",
        "10",
    )
    r = data["trend_backtest"]
    im, d = figure("04", "AFTER FEES", f"{r['bars_scored']} BARS   /   10 BP PER SIDE")
    for i, (name, v) in enumerate(
        [("Trend", r["net_return"]), ("Buy & hold", r["buy_hold_net"])]
    ):
        y = 184 + i * 119
        label(d, 52, y, name, 46, INK, 560)
        d.line((370, y, 1150, y), RULE, 54)
        d.line((370, y, 370 + 7800 * v, y), INK if i == 0 else GREEN, 54)
        label(d, 1386, y, f"{v:+.2%}", 49, INK, MONO, "rm")
    for x, v in [(370, "0%"), (760, "5%"), (1150, "10%")]:
        d.line((x, 369, x, 384), MID, 3)
        label(d, x, 408, v, 30, INK, MONO, "mm")
    im.save(OUT / "prices.png", optimize=True)


def flow():
    im, d = panel(1440, 334, BG)
    for y, one, two in [
        (93, "Question", "SKILL.md"),
        (244, "Python CLI", "Input file"),
    ]:
        for x, txt in [(166, one), (528, two)]:
            label(d, x, y, txt, 46, INK, 610, "mm")
        d.line((304, y, 384, y), GREEN, 3)
        d.polygon(((384, y), (371, y - 8), (371, y + 8)), GREEN)
        d.line([(665, y), (733, y), (733, 168), (817, 168)], GREEN, 3)
    d.polygon(((817, 168), (802, 159), (802, 177)), GREEN)
    d.rectangle((834, 103, 1104, 233), GREEN)
    label(d, 969, 168, "run.py", 48, BG, MONO, "mm")
    d.line((1104, 168, 1210, 168), GREEN, 3)
    d.polygon(((1210, 168), (1196, 159), (1196, 177)), GREEN)
    label(d, 1315, 168, "JSON", 49, INK, MONO, "mm")
    im.save(OUT / "flow.png", optimize=True)


if __name__ == "__main__":
    bridge()
    dcf()
    stress()
    prices()
    flow()
