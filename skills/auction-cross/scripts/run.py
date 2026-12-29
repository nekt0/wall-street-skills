"""Standalone calculator for auction-cross. See the adjacent SKILL.md for assumptions."""

import argparse
import json
import math
import sys
from pathlib import Path

TITLE = "Call Auction Clearing Price"
FIELDS = ("prices", "bids", "asks", "reference")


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

    prices, bids, asks = (vec(d, k) for k in ("prices", "bids", "asks"))
    n = same(prices, bids, asks)
    ref = num(d, "reference")
    require(
        ref > 0 and prices[0] > 0 and all(a < b for a, b in zip(prices, prices[1:])),
        "sort unique positive prices and provide a positive reference",
    )
    require(
        all(x.is_integer() and 0 <= x <= 1e12 for x in bids + asks), "use nonnegative whole units"
    )
    require(all(b or a for b, a in zip(bids, asks)), "omit levels empty on both sides")
    demand, supply = sum(int(b) for b in bids), 0
    sizes, imbalances = [], []
    for b, a in zip(bids, asks):
        supply += int(a)
        sizes.append(min(demand, supply))
        imbalances.append(demand - supply)
        demand -= int(b)
    best = min(
        range(n),
        key=lambda i: (
            -sizes[i],
            abs(imbalances[i]),
            abs(Decimal(str(prices[i])) - Decimal(str(ref))),
            i,
        ),
    )
    return {
        "price": prices[best] if sizes[best] else None,
        "matched": sizes[best],
        "imbalance": imbalances[best] if sizes[best] else None,
        "candidate_sizes": sizes,
        "candidate_imbalances": imbalances,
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
