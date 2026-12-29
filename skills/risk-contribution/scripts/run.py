"""Standalone calculator for risk-contribution. See the adjacent SKILL.md for assumptions."""

import argparse
import json
import math
import statistics
import sys
from pathlib import Path

TITLE = "Asset risk contributions"
FIELDS = ("weights", "returns", "periods_per_year")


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


def same(*arrays):
    size = len(arrays[0])
    require(all(len(a) == size for a in arrays), "Arrays must have equal lengths")
    return size


def calculate(d):
    w = vec(d, "weights")
    f = integer(d, "periods_per_year")
    require(math.isclose(sum(w), 1), "Weights must sum to one")
    require(isinstance(d["returns"], list) and len(d["returns"]) >= 2, "At least two rows required")
    a = [vec({"row": r}, "row") for r in d["returns"]]
    for r in a:
        same(w, r)
        require(min(r) >= -1, "Returns below -100% are invalid")
    p = [sum(x * y for x, y in zip(w, r)) for r in a]
    s = statistics.stdev(p)
    scale = max(math.fsum(abs(x * y) for x, y in zip(w, r)) for r in a)
    require(
        s > 1e-12 * scale,
        "Constant or numerically indistinguishable portfolio returns have undefined volatility shares",
    )
    contrib = [x * statistics.covariance(col, p) / s for x, col in zip(w, zip(*a))]
    return {
        "annual_volatility": s * math.sqrt(f),
        "vol_contributions": [v * math.sqrt(f) for v in contrib],
        "risk_shares": [v / s for v in contrib],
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
