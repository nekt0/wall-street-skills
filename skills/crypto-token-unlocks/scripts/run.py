"""Standalone calculator for crypto-token-unlocks. See the adjacent SKILL.md for assumptions."""

import argparse
import json
import math
import sys
from pathlib import Path

TITLE = "Token Unlock Calendar"
FIELDS = ("starting_float", "allocations", "first_months", "tranches", "months")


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


def same(*arrays):
    size = len(arrays[0])
    require(all(len(a) == size for a in arrays), "Arrays must have equal lengths")
    return size


def calculate(d):
    initial, horizon = num(d, "starting_float"), integer(d, "months", 1, 1200)
    amounts, starts, counts = (vec(d, k) for k in ("allocations", "first_months", "tranches"))
    same(amounts, starts, counts)
    require(min(amounts) > 0 and initial > 0, "positive float and allocations required")
    require(
        all(x.is_integer() and 1 <= x <= 120000 for x in starts + counts),
        "invalid first month or tranche count",
    )
    from decimal import Decimal, localcontext

    with localcontext() as ctx:
        ctx.prec = 44
        changes = [Decimal(0)] * (horizon + 1)
        for amount, start, count in zip(amounts, starts, counts):
            first = int(start) - 1
            if first < horizon:
                part = Decimal(str(amount)) / int(count)
                changes[first] += part
                changes[min(first + int(count), horizon)] -= part
        amounts_out, rates, running, supply = [], [], Decimal(0), Decimal(str(initial))
        for delta in changes[:-1]:
            running += delta
            release = max(Decimal(0), running)
            amounts_out.append(float(release))
            rates.append(float(release / supply))
            supply += release
    peak = max(amounts_out)
    return {
        "monthly_unlocks": amounts_out,
        "relative_to_prior_float": rates,
        "ending_float": float(supply),
        "peak_month": amounts_out.index(peak) + 1 if peak > 0 else None,
        "float_growth": sum(amounts_out) / initial,
        "still_locked": max(0, sum(amounts) - sum(amounts_out)),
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
