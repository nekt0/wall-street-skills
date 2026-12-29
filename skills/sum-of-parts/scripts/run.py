"""Standalone calculator for sum-of-parts. See the adjacent SKILL.md for assumptions."""

import argparse
import json
import math
import sys
from pathlib import Path

TITLE = "Sum of the Parts Valuation"
FIELDS = ("division_ebitda", "multiples", "central_cost", "overhead_multiple", "net_debt", "shares")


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
    earnings, multiples = vec(d, "division_ebitda", 2), vec(d, "multiples", 2)
    same(earnings, multiples)
    central, cost_multiple, debt, shares = (
        num(d, k) for k in ("central_cost", "overhead_multiple", "net_debt", "shares")
    )
    require(
        min(earnings + multiples) > 0 and shares > 0,
        "Need positive division EBITDA, multiples and shares",
    )
    require(
        central >= 0 and cost_multiple >= 0, "Use nonnegative overhead and capitalization multiple"
    )
    values = [x * m for x, m in zip(earnings, multiples)]
    gross = math.fsum(values)
    drag = central * cost_multiple
    ev = gross - drag
    group = math.fsum(earnings) - central
    return {
        "division_values": values,
        "gross_weights": [v / gross for v in values],
        "central_drag": drag,
        "enterprise_value": ev,
        "implied_group_multiple": ev / group if group > 0 else None,
        "equity_value": ev - debt,
        "per_share": (ev - debt) / shares,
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
