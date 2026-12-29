"""Standalone calculator for crypto-gas-budget. See the adjacent SKILL.md for assumptions."""

import argparse
import json
import math
import sys
from pathlib import Path

TITLE = "Ethereum Execution Fee Budget"
FIELDS = ("gas_limit", "gas_used", "base_gwei", "tip_cap_gwei", "max_gwei", "eth_price")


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
    limit = integer(d, "gas_limit", 1, 10**12)
    used = integer(d, "gas_used", 1, limit)
    base, tip, cap, price = (
        num(d, k) for k in ("base_gwei", "tip_cap_gwei", "max_gwei", "eth_price")
    )
    require(
        0 <= tip <= cap and base >= 0 and price > 0,
        "invalid base fee, tip cap, fee cap or ETH price",
    )
    require(
        cap >= base,
        "base fee exceeds the fee cap, so the transaction cannot be included at this base fee",
    )
    effective_tip = min(tip, cap - base)
    burn = used * base / 1e9
    tip_eth = used * effective_tip / 1e9
    maximum = limit * cap / 1e9
    total = burn + tip_eth
    return {
        "effective_gwei": base + effective_tip,
        "burn_eth": burn,
        "tip_eth": tip_eth,
        "actual_eth": total,
        "actual_cash": total * price,
        "max_eth": maximum,
        "max_cash": maximum * price,
        "unused_budget_eth": maximum - total,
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
