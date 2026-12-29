"""Standalone calculator for crypto-staking-dilution. See the adjacent SKILL.md for assumptions."""

import argparse
import json
import math
import sys
from pathlib import Path

TITLE = "Staking Rewards vs Supply Growth"
FIELDS = ("starting_units", "gross_rates", "supply_growth", "commission", "unit_losses")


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
    initial, commission = num(d, "starting_units"), num(d, "commission")
    rates, inflation, losses = (vec(d, k) for k in ("gross_rates", "supply_growth", "unit_losses"))
    same(rates, inflation, losses)
    require(initial > 0 and 0 <= commission <= 1, "check units and commission")
    require(
        min(rates) >= 0 and min(inflation) > -1 and min(losses) >= 0,
        "invalid rewards, supply or losses",
    )
    balance, gross, path = initial, 0, []
    for rate, loss in zip(rates, losses):
        reward = balance * rate
        gross += reward
        balance += reward * (1 - commission) - loss
        require(balance >= 0, "period loss exceeds the token balance")
        path.append(balance)
    supply_factor = math.prod(1 + g for g in inflation)
    require(supply_factor > 0, "supply path too small")
    return {
        "ending_units": balance,
        "unit_path": path,
        "net_rewards": gross * (1 - commission),
        "commission_units": gross * commission,
        "units_lost": sum(losses),
        "net_unit_return": balance / initial - 1,
        "supply_return": supply_factor - 1,
        "relative_ownership_change": balance / initial / supply_factor - 1,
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
