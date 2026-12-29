"""Standalone calculator for crypto-venue-premium. See the adjacent SKILL.md for assumptions."""

import argparse
import json
import math
import sys
from pathlib import Path

TITLE = "Cross-Venue Premium Audit"
FIELDS = (
    "quantity",
    "entry_ask",
    "exit_bid",
    "entry_fx",
    "exit_fx",
    "entry_bps",
    "exit_bps",
    "withdraw_units",
    "cash_cost",
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def number(value, key):
    require(type(value) in (float, int) and math.isfinite(value), f"{key} must be a finite number")
    return float(value)


def num(d, key):
    return number(d[key], key)


def calculate(d):
    q, ask, bid, fx1, fx2 = (
        num(d, k) for k in ("quantity", "entry_ask", "exit_bid", "entry_fx", "exit_fx")
    )
    buy, sell, lost, fixed = (
        num(d, k) for k in ("entry_bps", "exit_bps", "withdraw_units", "cash_cost")
    )
    require(min(q, ask, bid, fx1, fx2) > 0, "check quantity, quotes and FX")
    require(0 <= lost < q and fixed >= 0, "invalid withdrawal or cash charge")
    require(0 <= buy < 10000 and 0 <= sell < 10000, "invalid fee in basis points")
    cash_out = q * ask * fx1 * (1 + buy / 10000) + fixed
    delivered = q - lost
    proceeds_per_bid = delivered * fx2 * (1 - sell / 10000)
    net = bid * proceeds_per_bid
    return {
        "displayed_premium": bid * fx2 / (ask * fx1) - 1,
        "delivered": delivered,
        "cash_out": cash_out,
        "net_proceeds": net,
        "net_cash": net - cash_out,
        "net_return": net / cash_out - 1,
        "break_even_exit_bid": cash_out / proceeds_per_bid,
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
