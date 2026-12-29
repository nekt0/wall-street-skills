"""Standalone calculator for return-autocorrelation. See the adjacent SKILL.md for assumptions."""

import argparse
import json
import math
import statistics
import sys
from pathlib import Path

TITLE = "Lagged return dependence"
FIELDS = ("returns", "max_lag")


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
    r, m = vec(d, "returns", 3), integer(d, "max_lag")
    require(
        m <= len(r) - 2 and min(r) < max(r),
        "need varying returns and at least two pairs at max_lag",
    )
    require(m * len(r) <= 10000000, "use fewer lags or a shorter sample")
    mean = statistics.fmean(r)
    z = [v - mean for v in r]
    ss = math.fsum(v * v for v in z)
    require(ss > 0, "return variation too small")
    acf = [math.fsum(a * b for a, b in zip(z, z[k:])) / ss for k in range(1, m + 1)]
    idx = max(range(m), key=lambda i: abs(acf[i]))
    return {
        "acf": acf,
        "strongest_lag": idx + 1,
        "strongest_acf": acf[idx],
        "pairs_at_strongest": len(r) - idx - 1,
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
