"""Standalone calculator for position-sizing. See the adjacent SKILL.md for assumptions."""

import argparse
import json
import math
import sys
from pathlib import Path

TITLE = "Position sizing under a loss budget"
FIELDS = ("side", "entry", "stop", "risk_cash", "max_notional", "cost_per_unit", "lot")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def number(value, key):
    require(type(value) in (float, int) and math.isfinite(value), f"{key} must be a finite number")
    return float(value)


def num(d, key):
    return number(d[key], key)


def integer(d, key, minimum=1, maximum=100000):
    n = d[key]
    require(
        type(n) is int and minimum <= n <= maximum,
        f"{key} must be an integer in [{minimum}, {maximum}]",
    )
    return n


def calculate(d):
    from decimal import Decimal

    require(d["side"] in ("long", "short"), "side must be long or short")
    entry, stop, risk, cap, fee = [
        Decimal(str(num(d, k)))
        for k in ("entry", "stop", "risk_cash", "max_notional", "cost_per_unit")
    ]
    lot = integer(d, "lot", 1, 10**9)
    require(
        min(entry, stop, risk, cap) > 0 and fee >= 0,
        "Use positive prices and caps, nonnegative costs",
    )
    require(
        (entry > stop if d["side"] == "long" else entry < stop),
        "Stop must be adverse for this side",
    )
    unit = abs(entry - stop) + fee
    r, n = risk / unit, cap / entry
    size = int(min(r, n) // lot) * lot
    return {
        "units": size,
        "notional": float(size * entry),
        "loss_at_stop": float(size * unit),
        "unused_risk": float(risk - size * unit),
        "binding": "risk" if r < n else "both" if n == r else "notional",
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
