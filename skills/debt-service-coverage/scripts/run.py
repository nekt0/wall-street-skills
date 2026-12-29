"""Standalone calculator for debt-service-coverage. See the adjacent SKILL.md for assumptions."""

import argparse
import json
import math
import sys
from pathlib import Path

TITLE = "Debt Service Coverage"
FIELDS = ("available_cash", "principal", "interest", "minimum_ratio")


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
    cash, principal, interest = (vec(d, k) for k in ("available_cash", "principal", "interest"))
    same(cash, principal, interest)
    threshold = num(d, "minimum_ratio")
    require(min(principal + interest) >= 0 and threshold > 0, "Check payments and minimum_ratio")
    debt = [p + i for p, i in zip(principal, interest)]
    ratios = [v / s if s else None for v, s in zip(cash, debt)]
    headroom = [v - s * threshold for v, s in zip(cash, debt)]
    breaches = [
        i
        for i, (s, h) in enumerate(zip(debt, headroom), 1)
        if s > 0 and h < 0 and not math.isclose(cash[i - 1], s * threshold, rel_tol=1e-12)
    ]
    return {
        "coverage": ratios,
        "headroom": headroom,
        "breach_periods": breaches,
        "minimum_observed": min((r for r in ratios if r is not None), default=None),
        "total_shortfall": math.fsum(-headroom[i - 1] for i in breaches),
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
