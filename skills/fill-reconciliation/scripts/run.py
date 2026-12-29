"""Standalone calculator for fill-reconciliation. See the adjacent SKILL.md for assumptions."""

import argparse
import json
import math
import sys
from pathlib import Path

TITLE = "Fill Reconciliation"
FIELDS = ("broker", "ledger")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def number(value, key):
    require(type(value) in (float, int) and math.isfinite(value), f"{key} must be a finite number")
    return float(value)


def num(d, key):
    return number(d[key], key)


def calculate(d):
    from decimal import Decimal

    fields = ("qty", "price", "fee")

    def load(rows):
        require(isinstance(rows, list), "expected a list of fills")
        by_id, units, cash = {}, Decimal(0), Decimal(0)
        for row in rows:
            require(
                isinstance(row, dict) and set(row) == {"id", *fields},
                "expected id, qty, price, fee",
            )
            key = row["id"]
            require(
                isinstance(key, str) and key.strip() and key not in by_id,
                "missing or duplicate execution id",
            )
            q, p, f = (Decimal(str(num(row, k))) for k in fields)
            require(q != 0 and p > 0 and f >= 0, "invalid quantity, price or fee")
            units += q
            cash -= q * p + f
            by_id[key] = (q, p, f)
        return by_id, units, cash

    a, qa, ca = load(d["broker"])
    b, qb, cb = load(d["ledger"])
    require(a or b, "no fills provided")
    only_a, only_b = sorted(a.keys() - b.keys()), sorted(b.keys() - a.keys())
    mismatches = {
        k: [f for f, x, y in zip(fields, a[k], b[k]) if x != y]
        for k in sorted(a.keys() & b.keys())
        if a[k] != b[k]
    }
    return {
        "broker_only": only_a,
        "ledger_only": only_b,
        "mismatched_fields": mismatches,
        "unmatched_count": len(only_a) + len(only_b),
        "mismatch_count": len(mismatches),
        "quantity_delta": float(qa - qb),
        "cash_delta": float(ca - cb),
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
