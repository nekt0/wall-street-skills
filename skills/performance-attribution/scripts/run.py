"""Standalone calculator for performance-attribution. See the adjacent SKILL.md for assumptions."""

import argparse
import json
import math
import sys
from pathlib import Path

TITLE = "Brinson performance attribution"
FIELDS = ("weights", "benchmark_weights", "returns", "benchmark_returns")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def number(value, key):
    require(type(value) in (float, int) and math.isfinite(value), f"{key} must be a finite number")
    return float(value)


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
    w, b, r, s = [
        vec(d, k) for k in ("weights", "benchmark_weights", "returns", "benchmark_returns")
    ]
    same(w, b, r, s)
    require(min(w + b) >= 0 and all(math.isclose(sum(a), 1) for a in [w, b]), "Invalid weights")
    require(min(r + s) >= -1, "Returns cannot be below -100%")
    bench = sum(x * y for x, y in zip(b, s))
    pf = sum(x * y for x, y in zip(w, r))
    terms = [
        {
            "allocation": (x - y) * (v - bench),
            "selection": y * (u - v),
            "interaction": (x - y) * (u - v),
        }
        for x, y, u, v in zip(w, b, r, s)
    ]
    return {
        "portfolio": pf,
        "benchmark": bench,
        "excess": pf - bench,
        "by_sector": terms,
        **{k: sum(row[k] for row in terms) for k in terms[0]},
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
