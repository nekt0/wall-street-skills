"""Standalone calculator for paper-ledger. See the adjacent SKILL.md for assumptions."""

import argparse
import json
import math
import sys
from pathlib import Path

TITLE = "Paper Trading Ledger"
FIELDS = ("starting_cash", "units", "prices", "fees", "mark")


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
    from decimal import Decimal

    cash = Decimal(str(num(d, "starting_cash")))
    mark = Decimal(str(num(d, "mark")))
    units, prices, fees = (vec(d, k) for k in ("units", "prices", "fees"))
    same(units, prices, fees)
    require(cash >= 0 and mark > 0 and min(prices) > 0 and min(fees) >= 0, "check money amounts")
    held, pool, realized = 0, Decimal(0), Decimal(0)
    for i, (n, price, charge) in enumerate(zip(units, prices, fees)):
        require(n != 0 and n.is_integer() and abs(n) <= 1e12, "use nonzero whole shares")
        n, p, fee = int(n), Decimal(str(price)), Decimal(str(charge))
        require(held + n >= 0, f"short sale at fill {i + 1}")
        cash -= n * p + fee
        require(cash >= 0, f"insufficient cash at fill {i + 1}")
        if n > 0:
            pool += n * p + fee
        else:
            released = pool if held == -n else pool * (-n) / held
            realized += (-n) * p - fee - released
            pool -= released
        held += n
    return {
        "cash": float(cash),
        "units_held": held,
        "pooled_cost": float(pool),
        "average_cost": float(pool / held) if held else None,
        "realized": float(realized),
        "unrealized": float(held * mark - pool),
        "equity": float(cash + held * mark),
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
