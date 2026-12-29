"""Standalone calculator for minimum-variance. See the adjacent SKILL.md for assumptions."""

import argparse
import json
import math
import sys
from pathlib import Path

TITLE = "Two-asset minimum variance"
FIELDS = ("vol_a", "vol_b", "correlation")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def number(value, key):
    require(type(value) in (float, int) and math.isfinite(value), f"{key} must be a finite number")
    return float(value)


def num(d, key):
    return number(d[key], key)


def calculate(d):
    a, b, r = num(d, "vol_a"), num(d, "vol_b"), num(d, "correlation")
    require(min(a, b) > 0 and -1 <= r <= 1, "Invalid volatility or correlation")
    denom = (a - b) ** 2 + 2 * a * b * (1 - r)
    raw = (b * b - a * b * r) / denom if denom else None
    x = max(0, min(1, raw)) if raw is not None else 0.5

    def vol(w):
        return math.sqrt(max(0, (w * a) ** 2 + ((1 - w) * b) ** 2 + 2 * w * (1 - w) * a * b * r))

    return {
        "weight_a": x,
        "weight_b": 1 - x,
        "volatility": vol(x),
        "equal_weight_volatility": vol(0.5),
        "unconstrained_a": raw,
        "unique": bool(denom),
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
