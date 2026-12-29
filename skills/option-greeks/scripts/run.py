"""Standalone calculator for option-greeks. See the adjacent SKILL.md for assumptions."""

import argparse
import json
import math
import statistics
import sys
from pathlib import Path

TITLE = "European option Greeks"
FIELDS = ("kind", "spot", "strike", "years", "volatility", "rate", "dividend_yield")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def number(value, key):
    require(type(value) in (float, int) and math.isfinite(value), f"{key} must be a finite number")
    return float(value)


def num(d, key):
    return number(d[key], key)


def calculate(d):
    s, k, t, v, r, q = [
        num(d, key) for key in ("spot", "strike", "years", "volatility", "rate", "dividend_yield")
    ]
    require(
        min(s, k, t, v) > 0 and d["kind"] in ("call", "put"),
        "Positive inputs and call or put required",
    )
    sign = 1 if d["kind"] == "call" else -1
    N = statistics.NormalDist()
    w = v * math.sqrt(t)
    d1 = (math.log(s / k) + (r - q + v * v / 2) * t) / w
    d2 = d1 - w
    a, b = math.exp(-q * t), math.exp(-r * t)
    c1, c2, p = N.cdf(sign * d1), N.cdf(sign * d2), N.pdf(d1)
    theta = -s * a * p * v / (2 * math.sqrt(t)) + sign * (q * s * a * c1 - r * k * b * c2)
    return {
        "price": sign * (s * a * c1 - k * b * c2),
        "delta": sign * a * c1,
        "gamma": a * p / (s * w),
        "vega_per_point": s * a * p * math.sqrt(t) / 100,
        "theta_per_day": theta / 365,
        "rho_per_point": sign * k * t * b * c2 / 100,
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
