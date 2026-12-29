"""Standalone calculator for implementation-shortfall. See the adjacent SKILL.md for assumptions."""

import argparse
import json
import math
import sys
from pathlib import Path

TITLE = "Implementation Shortfall"
FIELDS = ("side", "target", "decision", "arrival", "filled", "average_fill", "final_mark", "fees")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def number(value, key):
    require(type(value) in (float, int) and math.isfinite(value), f"{key} must be a finite number")
    return float(value)


def num(d, key):
    return number(d[key], key)


def calculate(d):
    require(d["side"] in ("buy", "sell"), "choose buy or sell")
    sign = 1 if d["side"] == "buy" else -1
    q, f, p = (num(d, k) for k in ("target", "filled", "average_fill"))
    start, arrival, end, fees = (num(d, k) for k in ("decision", "arrival", "final_mark", "fees"))
    require(q > 0 and 0 <= f <= q, "filled must lie between zero and the positive target")
    require(min(start, arrival, end) > 0 and fees >= 0, "check prices and fees")
    require((f == p == 0) or (f > 0 and p > 0), "average_fill must match filled status")
    delay = sign * f * (arrival - start)
    execution = sign * f * (p - arrival)
    opportunity = sign * (q - f) * (end - start)
    total = delay + execution + opportunity + fees
    return {
        "delay": delay,
        "execution": execution,
        "opportunity": opportunity,
        "fees": fees,
        "unfilled": q - f,
        "shortfall": total,
        "shortfall_bps": 10000 * total / (start * q),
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
