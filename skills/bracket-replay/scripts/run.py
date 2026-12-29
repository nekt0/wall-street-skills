"""Standalone calculator for bracket-replay. See the adjacent SKILL.md for assumptions."""

import argparse
import json
import math
import sys
from pathlib import Path

TITLE = "Stop and Target Replay"
FIELDS = ("entry", "stop", "target", "open", "high", "low", "close")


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
    entry, stop, target = (num(d, k) for k in ("entry", "stop", "target"))
    require(0 < stop < entry < target, "need positive stop below entry below target")
    values = [vec(d, k) for k in ("open", "high", "low", "close")]
    n = same(*values)
    for o, h, low_price, c in zip(*values):
        require(0 < low_price <= min(o, c) <= max(o, c) <= h, "invalid OHLC bar")

    def result(bar, status, lo, hi):
        return {
            "bar": bar,
            "status": status,
            "worst_exit": lo,
            "best_exit": hi,
            "worst_return": lo / entry - 1,
            "best_return": hi / entry - 1,
        }

    for i, (o, h, low_price, c) in enumerate(zip(*values), 1):
        if o <= stop or o >= target:
            return result(i, "open_stop" if o <= stop else "open_target", o, o)
        if low_price <= stop and h >= target:
            return result(i, "ambiguous", stop, target)
        if low_price <= stop:
            return result(i, "stop", stop, stop)
        if h >= target:
            return result(i, "target", target, target)
    return result(n, "marked", values[3][-1], values[3][-1])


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
