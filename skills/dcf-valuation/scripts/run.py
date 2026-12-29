"""Standalone calculator for dcf-valuation. See the adjacent SKILL.md for assumptions."""

import argparse
import json
import math
import sys
from pathlib import Path

TITLE = "Discounted Cash Flow Valuation"
FIELDS = ("fcff", "wacc", "terminal_growth", "net_debt", "shares")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def number(value, key):
    require(type(value) in (float, int) and math.isfinite(value), f"{key} must be a finite number")
    return float(value)


def num(d, key):
    return number(d[key], key)


def vec(d, key, minimum=1):
    values = d[key]
    require(
        isinstance(values, list) and len(values) >= minimum,
        f"{key} must contain at least {minimum} values",
    )
    return [number(value, f"{key}[{i}]") for i, value in enumerate(values)]


def calculate(d):
    flows = vec(d, "fcff")
    rate, g, debt, shares = (num(d, k) for k in ("wacc", "terminal_growth", "net_debt", "shares"))
    require(
        len(flows) <= 100 and flows[-1] > 0,
        "Use up to 100 annual cash flows with a positive final year",
    )
    require(rate > g > -1 and shares > 0, "Require wacc > terminal_growth > -1 and positive shares")

    def discounted(r):
        schedule = [cash / (1 + r) ** year for year, cash in enumerate(flows, 1)]
        terminal = flows[-1] * (1 + g) / (r - g)
        terminal_pv = terminal / (1 + r) ** len(flows)
        return schedule, terminal, terminal_pv, math.fsum(schedule) + terminal_pv

    schedule, terminal, tail, ev = discounted(rate)
    lower = rate - 0.01
    valid_lower = lower > g and not math.isclose(lower, g, rel_tol=1e-12, abs_tol=1e-14)
    return {
        "discounted_fcff": schedule,
        "pv_forecast": math.fsum(schedule),
        "terminal_value_at_exit": terminal,
        "pv_terminal": tail,
        "terminal_weight": tail / ev if ev > 0 else None,
        "enterprise_value": ev,
        "equity_value": ev - debt,
        "per_share": (ev - debt) / shares,
        "per_share_wacc_minus_100bps": (discounted(lower)[3] - debt) / shares
        if valid_lower
        else None,
        "per_share_wacc_plus_100bps": (discounted(rate + 0.01)[3] - debt) / shares,
    }


def unique_keys(pairs):
    obj = {}
    for key, value in pairs:
        require(key not in obj, f"Duplicate JSON field {key}")
        obj[key] = value
    return obj


def validate_numbers(value):
    if type(value) in (int, float):
        require(math.isfinite(value), "Non-finite number")
    elif isinstance(value, list):
        for elem in value:
            validate_numbers(elem)
    elif isinstance(value, dict):
        for elem in value.values():
            validate_numbers(elem)


def evaluate(data):
    require(isinstance(data, dict), "Supply one JSON object")
    missing = sorted(set(FIELDS) - data.keys())
    extra = sorted(data.keys() - set(FIELDS))
    require(not missing, f"Missing fields {missing}")
    require(not extra, f"Unexpected fields {extra}")
    validate_numbers(data)
    result = calculate(data)
    validate_numbers(result)
    return result


def main():
    parser = argparse.ArgumentParser(description=TITLE)
    parser.add_argument("file", help="UTF-8 JSON path, or - to read JSON from stdin")
    args = parser.parse_args()
    try:
        raw = sys.stdin.buffer.read() if args.file == "-" else Path(args.file).read_bytes()
        source = json.loads(raw.decode("utf-8-sig"), object_pairs_hook=unique_keys)
        result = evaluate(source)
        print(json.dumps(result, indent=2, allow_nan=False))
    except (ValueError, ArithmeticError, LookupError, TypeError, OSError, RecursionError) as exc:
        parser.error(ascii(str(exc))[1:-1])


if __name__ == "__main__":
    main()
