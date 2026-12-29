"""Standalone calculator for moving-average-backtest. See the adjacent SKILL.md for assumptions."""

import argparse
import json
import math
import sys
from pathlib import Path

TITLE = "Next-open trend backtest"
FIELDS = ("opens", "closes", "window", "fee_bps")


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
    op, cl = vec(d, "opens", 3), vec(d, "closes", 3)
    n = same(op, cl)
    w, fee = integer(d, "window", 2), num(d, "fee_bps") / 10000
    require(n > w and 0 <= fee < 1, "need more bars than window and fees from 0 to below 10000 bps")
    require(min(op) > 0 and min(cl) > 0, "prices must be positive")
    require((n - w) * w <= 10000000, "use a smaller series or window")
    wealth, entry = 1.0, None
    trips = held = 0
    for i in range(w, n):
        want = math.fsum(cl[i - 1] - price for price in cl[i - w : i]) > 0
        if want and entry is None:
            entry = op[i]
        elif not want and entry is not None:
            wealth *= op[i] / entry
            trips += 1
            entry = None
        held += int(want)
    if entry is not None:
        wealth *= cl[-1] / entry
        trips += 1
    hold = cl[-1] / op[w]
    return {
        "gross_return": wealth - 1,
        "net_return": wealth * (1 - fee) ** (2 * trips) - 1,
        "buy_hold_gross": hold - 1,
        "buy_hold_net": hold * (1 - fee) ** 2 - 1,
        "round_trips": trips,
        "bars_held": held,
        "bars_scored": n - w,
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
