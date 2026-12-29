"""Standalone calculator for purchase-price-allocation. See the adjacent SKILL.md for assumptions."""

import argparse
import json
import math
import sys
from pathlib import Path

TITLE = "Purchase Price Allocation"
FIELDS = (
    "consideration",
    "net_book_assets",
    "tangible_step_up",
    "new_intangibles",
    "other_net_adjustment",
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
    paid, base, tangible, intangible, other, tax = (
        num(d, k)
        for k in (
            "consideration",
            "net_book_assets",
            "tangible_step_up",
            "new_intangibles",
            "other_net_adjustment",
            "tax_rate",
        )
    )
    require(
        paid > 0 and min(tangible, intangible) >= 0 and 0 <= tax <= 1,
        "Check purchase price, step-ups and tax rate",
    )
    uplift = tangible + intangible
    dtl = uplift * tax
    net = base + uplift + other - dtl
    goodwill = max(0.0, paid - net)
    return {
        "deferred_tax_liability": dtl,
        "net_identifiable_assets": net,
        "goodwill": goodwill,
        "potential_bargain_excess": max(0.0, net - paid),
        "goodwill_fraction": goodwill / paid,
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
