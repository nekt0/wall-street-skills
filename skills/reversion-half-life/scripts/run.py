"""Standalone calculator for reversion-half-life. See the adjacent SKILL.md for assumptions."""

import argparse
import json
import math
import statistics
import sys
from pathlib import Path

TITLE = "Mean-reversion half-life"
FIELDS = ("spread",)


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


def calculate(d):
    x = vec(d, "spread", 4)
    prior, future = x[:-1], x[1:]
    require(max(prior) > min(prior), "lagged spread must vary")
    line = statistics.linear_regression(prior, future)
    phi, c = line.slope, line.intercept
    stable = abs(phi) < 1
    if not stable:
        status, half = "nonstationary", None
    elif phi == 0:
        status, half = "no_persistence", 1.0
    else:
        status = "oscillating" if phi < 0 else "monotone"
        half = math.log(0.5) / math.log(abs(phi))
    return {
        "phi": phi,
        "intercept": c,
        "equilibrium": c / (1 - phi) if stable else None,
        "half_life_periods": half,
        "status": status,
        "next_conditional_mean": c + phi * x[-1],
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
