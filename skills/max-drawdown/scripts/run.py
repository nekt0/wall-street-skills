"""Standalone calculator for max-drawdown. See the adjacent SKILL.md for assumptions."""

import argparse
import json
import math
import sys
from pathlib import Path

TITLE = "Drawdown and recovery"
FIELDS = ("equity",)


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
    equity = vec(d, "equity", 2)
    require(min(equity) > 0, "equity must stay positive")
    peak = worst_peak = trough = 0
    maximum = 0.0
    for i, value in enumerate(equity):
        if value >= equity[peak]:
            peak = i
        loss = 1 - value / equity[peak]
        if loss > maximum:
            maximum, worst_peak, trough = loss, peak, i
    recovered = next(
        (i for i in range(trough, len(equity)) if equity[i] >= equity[worst_peak]), None
    )
    end = recovered if recovered is not None else len(equity) - 1
    return {
        "max_drawdown": maximum,
        "peak_index": worst_peak,
        "trough_index": trough,
        "recovered_index": recovered,
        "underwater_periods": end - worst_peak,
        "current_drawdown": 1 - equity[-1] / equity[peak],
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
