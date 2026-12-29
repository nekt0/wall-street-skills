"""Standalone calculator for deferred-revenue. See the adjacent SKILL.md for assumptions."""

import argparse
import json
import math
import sys
from pathlib import Path

TITLE = "Deferred Revenue Schedule"
FIELDS = ("opening", "deferrals", "released", "other", "reported_close")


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
    bal, end = num(d, "opening"), num(d, "reported_close")
    adds, used, other = (vec(d, k) for k in ("deferrals", "released", "other"))
    same(adds, used, other)
    require(
        min([bal, end] + adds + used) >= 0,
        "Balances, releases and new deferrals cannot be negative",
    )
    balances = []
    for i, (new, amount, adj) in enumerate(zip(adds, used, other), 1):
        before = math.fsum([bal, new, adj])
        require(
            before >= amount or math.isclose(before, amount, rel_tol=1e-12),
            f"Negative liability in period {i}",
        )
        bal = max(before - amount, 0.0)
        balances.append(bal)
    return {
        "balances": balances,
        "unexplained_close": end - bal,
        "total_released": math.fsum(used),
        "net_deferral": math.fsum(adds) - math.fsum(used),
        "other_movements": math.fsum(other),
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
