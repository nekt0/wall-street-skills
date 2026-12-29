"""Standalone calculator for cost-of-capital. See the adjacent SKILL.md for assumptions."""

import argparse
import json
import math
import sys
from pathlib import Path

TITLE = "Weighted Cost of Capital"
FIELDS = (
    "market_equity",
    "market_debt",
    "risk_free",
    "beta",
    "equity_premium",
    "borrowing_rate",
    "tax_rate",
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def number(value, key):
    require(type(value) in (float, int) and math.isfinite(value), f"{key} must be a finite number")
    return float(value)


def num(d, key):
    return number(d[key], key)


def calculate(d):
    eq, debt = num(d, "market_equity"), num(d, "market_debt")
    rf, beta, prem, rd, tax = (
        num(d, k) for k in ("risk_free", "beta", "equity_premium", "borrowing_rate", "tax_rate")
    )
    require(eq > 0 and debt >= 0, "Check market values of debt and equity")
    require(
        0 <= tax <= 1 and rf > -1 and rd >= 0 and prem >= 0, "Check annual rates and tax fraction"
    )
    re = rf + beta * prem
    require(re > -1, "Implied equity cost must exceed -100%")
    we, wd = eq / (eq + debt), debt / (eq + debt)
    after_tax = rd * (1 - tax)
    return {
        "cost_equity": re,
        "after_tax_debt_cost": after_tax,
        "equity_weight": we,
        "debt_weight": wd,
        "equity_contribution": we * re,
        "debt_contribution": wd * after_tax,
        "tax_shield_rate": wd * rd * tax,
        "wacc": we * re + wd * after_tax,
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
