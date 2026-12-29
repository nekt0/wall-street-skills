"""Standalone calculator for ipo-proceeds. See the adjacent SKILL.md for assumptions."""

import argparse
import json
import math
import sys
from pathlib import Path

TITLE = "IPO Proceeds and Dilution"
FIELDS = (
    "existing_shares",
    "new_shares",
    "secondary_shares",
    "offer_price",
    "underwriting_rate",
    "issuer_costs",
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
    old, new, secondary, price, rate, fees = (
        num(d, k)
        for k in (
            "existing_shares",
            "new_shares",
            "secondary_shares",
            "offer_price",
            "underwriting_rate",
            "issuer_costs",
        )
    )
    require(
        old > 0 and new >= 0 and 0 <= secondary <= old and new + secondary > 0,
        "Check offered and existing shares",
    )
    require(
        price > 0 and 0 <= rate < 1 and fees >= 0, "Check offer price, fees and underwriting rate"
    )
    post, gross = old + new, (new + secondary) * price
    return {
        "issuer_gross": new * price,
        "issuer_net": new * price * (1 - rate) - fees,
        "seller_net": secondary * price * (1 - rate),
        "total_offering": gross,
        "underwriting_total": gross * rate,
        "post_shares": post,
        "post_equity_value": post * price,
        "new_issue_fraction": new / post,
        "offered_fraction": (new + secondary) / post,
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
