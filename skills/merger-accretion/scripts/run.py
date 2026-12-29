"""Standalone calculator for merger-accretion. See the adjacent SKILL.md for assumptions."""

import argparse
import json
import math
import sys
from pathlib import Path

TITLE = "Merger EPS Accretion"
FIELDS = (
    "buyer_income",
    "buyer_shares",
    "issue_price",
    "target_income",
    "purchase_price",
    "debt_fraction",
    "debt_rate",
    "synergies",
    "amortization",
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
    buyer, shares, price, target, paid = (
        num(d, k)
        for k in ("buyer_income", "buyer_shares", "issue_price", "target_income", "purchase_price")
    )
    fraction, rate, gain, amort, tax = (
        num(d, k) for k in ("debt_fraction", "debt_rate", "synergies", "amortization", "tax_rate")
    )
    require(min(shares, price, paid) > 0, "Check share count and pricing")
    require(
        0 <= fraction <= 1 and 0 <= tax < 1 and min(rate, amort) >= 0,
        "Check financing, amortization and tax",
    )
    debt = paid * fraction
    issued = (paid - debt) / price
    expenses = debt * rate + amort
    income = buyer + target + (gain - expenses) * (1 - tax)
    before, after = buyer / shares, income / (shares + issued)
    neutral = (before * issued - target) / (1 - tax) + expenses
    return {
        "new_debt": debt,
        "issued_shares": issued,
        "pro_forma_income": income,
        "standalone_eps": before,
        "pro_forma_eps": after,
        "eps_change": after - before,
        "accretion": after / before - 1 if before > 0 else None,
        "neutral_synergies": neutral,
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
