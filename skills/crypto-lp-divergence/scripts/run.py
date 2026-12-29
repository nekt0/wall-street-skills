"""Standalone calculator for crypto-lp-divergence. See the adjacent SKILL.md for assumptions."""

import argparse
import json
import math
import sys
from pathlib import Path

TITLE = "Liquidity Provider vs Holding"
FIELDS = ("base_units", "initial_price", "final_price", "fees_earned", "costs")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def number(value, key):
    require(type(value) in (float, int) and math.isfinite(value), f"{key} must be a finite number")
    return float(value)


def num(d, key):
    return number(d[key], key)


def calculate(d):
    units, p0, p1, fees, costs = (
        num(d, k) for k in ("base_units", "initial_price", "final_price", "fees_earned", "costs")
    )
    require(
        min(units, p0, p1) > 0 and min(fees, costs) >= 0, "check deposits, prices and fee inputs"
    )
    scale = math.sqrt(p1) / math.sqrt(p0)
    base, quote = units / scale, units * p0 * scale
    hold, pool = units * (p0 + p1), 2 * quote
    gap = units * (math.sqrt(p1) - math.sqrt(p0)) ** 2
    return {
        "ending_base": base,
        "ending_quote": quote,
        "hold_value": hold,
        "pool_value": pool,
        "divergence": -gap / hold,
        "fee_break_even": costs + gap,
        "net_vs_hold": fees - costs - gap,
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
