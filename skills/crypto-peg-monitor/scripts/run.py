"""Standalone calculator for crypto-peg-monitor. See the adjacent SKILL.md for assumptions."""

import argparse
import json
import math
import sys
from pathlib import Path

TITLE = "Stablecoin Peg Excursions"
FIELDS = ("target", "prices", "minutes", "tolerance_bps")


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


def same(*arrays):
    size = len(arrays[0])
    require(all(len(a) == size for a in arrays), "Arrays must have equal lengths")
    return size


def calculate(d):
    from decimal import Decimal

    target, tol = num(d, "target"), num(d, "tolerance_bps")
    prices, durations = vec(d, "prices"), vec(d, "minutes")
    same(prices, durations)
    require(
        target > 0 and min(prices) > 0 and min(durations) > 0 and tol >= 0,
        "check peg prices, minutes and band",
    )
    ref, band = Decimal(str(target)), Decimal(str(tol))
    below = above = longest = current = weighted = 0
    worst, idx = -1, 0
    for i, (price, minutes) in enumerate(zip(prices, durations)):
        diff = (Decimal(str(price)) - ref) * 10000
        magnitude = float(abs(diff) / ref)
        if magnitude > worst:
            worst, idx = magnitude, i
        weighted += magnitude * minutes
        if abs(diff) > band * ref:
            if diff < 0:
                below += minutes
            else:
                above += minutes
            current += minutes
            longest = max(longest, current)
        else:
            current = 0
    return {
        "outside_minutes": above + below,
        "below_minutes": below,
        "above_minutes": above,
        "longest_minutes": longest,
        "outside_fraction": (above + below) / sum(durations),
        "extreme_price": prices[idx],
        "max_abs_bps": worst,
        "mean_abs_bps": weighted / sum(durations),
        "still_outside": current > 0,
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
