"""Standalone calculator for project-npv. See the adjacent SKILL.md for assumptions."""

import argparse
import json
import math
import sys
from pathlib import Path

TITLE = "Project NPV and Payback"
FIELDS = ("initial_cost", "annual_inflows", "discount_rate")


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
    cost, r = num(d, "initial_cost"), num(d, "discount_rate")
    flows = vec(d, "annual_inflows")
    require(cost > 0 and r > -1, "Require positive initial_cost and discount_rate above -1")
    require(
        len(flows) <= 100 and min(flows) >= 0 and max(flows) > 0,
        "Use 1 to 100 annual inflows and at least one positive",
    )
    pv = [amount / (1 + r) ** i for i, amount in enumerate(flows, 1)]
    payback, total = None, 0.0
    for year, amount in enumerate(pv):
        if (
            payback is None
            and amount > 0
            and (total + amount >= cost or math.isclose(total + amount, cost, rel_tol=1e-14))
        ):
            payback = year + min(1.0, (cost - total) / amount)
        total += amount

    def present(factor):
        amount = 0.0
        for v in reversed(flows):
            amount = (amount + v) * factor
        return amount

    lo, hi = 0.0, 1.0
    for _ in range(100):
        if present(hi) >= cost:
            break
        hi *= 2
    else:
        raise ValueError("IRR outside supported precision")
    for _ in range(180):
        mid = (lo + hi) / 2
        if present(mid) >= cost:
            hi = mid
        else:
            lo = mid
    factor = (lo + hi) / 2
    require(math.isclose(present(factor), cost, rel_tol=1e-10), "IRR did not converge")
    irr = 1 / factor - 1
    require(irr > -1, "IRR too close to -100% to represent")
    return {
        "discounted_inflows": pv,
        "npv": math.fsum(pv) - cost,
        "irr": irr,
        "profitability_index": math.fsum(pv) / cost,
        "discounted_payback_years": payback,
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
