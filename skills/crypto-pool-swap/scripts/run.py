"""Standalone calculator for crypto-pool-swap. See the adjacent SKILL.md for assumptions."""

import argparse
import json
import math
import sys
from pathlib import Path

TITLE = "Constant-Product Swap Analysis"
FIELDS = ("reserve_in", "reserve_out", "amount_in", "fee_bps")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def number(value, key):
    require(type(value) in (float, int) and math.isfinite(value), f"{key} must be a finite number")
    return float(value)


def num(d, key):
    return number(d[key], key)


def calculate(d):
    x, y, amount, fee = (num(d, k) for k in ("reserve_in", "reserve_out", "amount_in", "fee_bps"))
    require(
        min(x, y, amount) > 0 and 0 <= fee < 10000, "check reserves, amount and fee basis points"
    )
    net = amount * (1 - fee / 10000)
    require(net > 0, "net input too small")
    out = y * (net / (x + net))
    after_y = y * (x / (x + net))
    return {
        "amount_out": out,
        "input_fee": amount - net,
        "average_out_per_in": out / amount,
        "spot_out_per_in": y / x,
        "curve_discount": net / (x + net),
        "total_discount": 1 - (net / amount) * (x / (x + net)),
        "post_reserve_in": x + amount,
        "post_reserve_out": after_y,
        "post_out_per_in": after_y / (x + amount),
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
