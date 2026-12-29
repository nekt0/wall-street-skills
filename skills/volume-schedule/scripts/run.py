"""Standalone calculator for volume-schedule. See the adjacent SKILL.md for assumptions."""

import argparse
import json
import math
import sys
from pathlib import Path

TITLE = "Volume-Weighted Lot Schedule"
FIELDS = ("quantity", "lot_size", "volumes")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def number(value, key):
    require(type(value) in (float, int) and math.isfinite(value), f"{key} must be a finite number")
    return float(value)


def integer(d, key, minimum=1, maximum=100000):
    n = d[key]
    require(
        type(n) is int and minimum <= n <= maximum,
        f"{key} must be an integer in [{minimum}, {maximum}]",
    )
    return n


def vec(d, key, minimum=1):
    values = d[key]
    require(
        isinstance(values, list) and len(values) >= minimum,
        f"{key} must contain at least {minimum} values",
    )
    return [number(value, f"{key}[{i}]") for i, value in enumerate(values)]


def calculate(d):
    from fractions import Fraction
    from itertools import accumulate

    quantity = integer(d, "quantity", 1, 10**12)
    lot = integer(d, "lot_size", 1, quantity)
    volumes = vec(d, "volumes")
    require(
        min(volumes) >= 0 and max(volumes) > 0, "expect nonnegative volume with a positive total"
    )
    require(quantity % lot == 0, "quantity must be divisible by lot_size")
    exact = [Fraction(str(v)) for v in volumes]
    total, lots = sum(exact), quantity // lot
    quotas = [lots * v / total for v in exact]
    units = [int(a) for a in quotas]
    order = sorted(range(len(units)), key=lambda i: quotas[i] - units[i], reverse=True)
    for i in order[: lots - sum(units)]:
        units[i] += 1
    schedule = [n * lot for n in units]
    rates = [n / v if v else None for n, v in zip(schedule, volumes)]
    return {
        "total_lots": lots,
        "schedule": schedule,
        "cumulative": list(accumulate(schedule)),
        "participation": rates,
        "peak_participation": max(r for r in rates if r is not None),
        "average_participation": quantity / sum(volumes),
        "oversized_buckets": [i for i, r in enumerate(rates, 1) if r is not None and r > 1],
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
