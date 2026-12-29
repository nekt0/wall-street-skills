"""Standalone calculator for cash-conversion-cycle. See the adjacent SKILL.md for assumptions."""

import argparse
import json
import math
import statistics
import sys
from pathlib import Path

TITLE = "Cash Conversion Cycle"
FIELDS = (
    "days",
    "credit_sales",
    "cogs",
    "credit_purchases",
    "receivables",
    "inventory",
    "payables",
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def number(value, key):
    require(type(value) in (float, int) and math.isfinite(value), f"{key} must be a finite number")
    return float(value)


def num(d, key):
    return number(d[key], key)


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
    days = integer(d, "days", 1, 366)
    rates = []
    for name, flow in (
        ("receivables", "credit_sales"),
        ("inventory", "cogs"),
        ("payables", "credit_purchases"),
    ):
        pair, base = vec(d, name), num(d, flow)
        require(len(pair) == 2 and min(pair) >= 0, name + " requires two nonnegative balances")
        require(base > 0, flow + " must be positive")
        rates.append(statistics.mean(pair) * days / base)
    coll, inv, pay = rates
    return {
        "collection_days": coll,
        "inventory_days": inv,
        "payable_days": pay,
        "cycle_days": coll + inv - pay,
        "cash_per_collection_day": num(d, "credit_sales") / days,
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
