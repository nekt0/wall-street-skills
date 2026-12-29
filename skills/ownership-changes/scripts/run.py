"""Standalone calculator for ownership-changes. See the adjacent SKILL.md for assumptions."""

import argparse
import json
import math
import sys
from pathlib import Path

TITLE = "Institutional holdings changes"
FIELDS = ("prior", "current")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def number(value, key):
    require(type(value) in (float, int) and math.isfinite(value), f"{key} must be a finite number")
    return float(value)


def num(d, key):
    return number(d[key], key)


def calculate(d):
    a, b = d["prior"], d["current"]
    require(isinstance(a, dict) and isinstance(b, dict) and (a or b), "Supply two holdings maps")
    counts = dict.fromkeys(["initiated", "exited", "increased", "reduced", "unchanged"], 0)
    changes = {}
    for k in sorted(set(a) | set(b)):
        x, y = num(a, k) if k in a else 0, num(b, k) if k in b else 0
        require(
            k.strip() and (k not in a or x > 0) and (k not in b or y > 0),
            "Use named positive share positions",
        )
        label = (
            "initiated"
            if not x
            else "exited"
            if not y
            else "increased"
            if y > x
            else "reduced"
            if y < x
            else "unchanged"
        )
        counts[label] += 1
        changes[k] = {
            "classification": label,
            "share_delta": y - x,
            "relative_change": y / x - 1 if x else None,
        }
    return {**counts, "positions": changes}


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
