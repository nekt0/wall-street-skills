"""Standalone calculator for lbo-returns. See the adjacent SKILL.md for assumptions."""

import argparse
import json
import math
import sys
from pathlib import Path

TITLE = "Leveraged Buyout Returns"
FIELDS = (
    "entry_ebitda",
    "entry_multiple",
    "debt",
    "fees",
    "annual_cash",
    "exit_ebitda",
    "exit_multiple",
)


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


def calculate(d):
    entry, m0, debt, fees, end, m1 = (
        num(d, k)
        for k in ("entry_ebitda", "entry_multiple", "debt", "fees", "exit_ebitda", "exit_multiple")
    )
    flows = vec(d, "annual_cash")
    require(
        entry > 0 and m0 > 0 and min([debt, fees, end, m1] + flows) >= 0,
        "Check EBITDA, price and cash available for debt",
    )
    equity = entry * m0 + fees - debt
    require(equity > 0, "Initial sponsor equity must be positive")
    remaining, cash, schedule = debt, 0.0, []
    for flow in flows:
        pay = min(remaining, flow)
        remaining -= pay
        cash += flow - pay
        schedule.append(remaining)
    raw = end * m1 + cash - remaining
    proceeds = max(0.0, raw)
    moic = proceeds / equity
    return {
        "initial_equity": equity,
        "debt_schedule": schedule,
        "retained_cash": cash,
        "debt_reduction": debt - remaining,
        "earnings_effect": (end - entry) * m0,
        "multiple_effect": end * (m1 - m0),
        "raw_exit_equity": raw,
        "exit_equity": proceeds,
        "moic": moic,
        "annualized_return": moic ** (1 / len(flows)) - 1,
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
