"""Standalone calculator for bond-duration. See the adjacent SKILL.md for assumptions."""

import argparse
import json
import math
import sys
from pathlib import Path

TITLE = "Bond duration and repricing"
FIELDS = ("face", "coupon", "annual_yield", "payments_per_year", "periods", "shock_bps")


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


def calculate(d):
    face, c, y, shock = [num(d, k) for k in ("face", "coupon", "annual_yield", "shock_bps")]
    f, n = integer(d, "payments_per_year", 1, 365), integer(d, "periods", 1, 30000)
    shift = shock / 10000
    require(
        face > 0 and c >= 0 and min(y, y + shift) > -f, "Invalid bond terms or yield after shock"
    )

    def cashflows(rate):
        return [
            (face * c / f + (face if i == n else 0)) * (1 + rate / f) ** (-i)
            for i in range(1, n + 1)
        ]

    pv = cashflows(y)
    price = sum(pv)
    require(price > 0, "Insufficient numerical range for this yield")
    mac = sum(i * v / f for i, v in enumerate(pv, 1)) / price
    mod = mac / (1 + y / f)
    after = sum(cashflows(y + shift))
    return {
        "price": price,
        "macaulay_years": mac,
        "modified_years": mod,
        "dv01": mod * price / 10000,
        "shocked_price": after,
        "exact_change": after - price,
        "linear_change": -mod * price * shift,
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
