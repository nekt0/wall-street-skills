"""Standalone calculator for session-attribution. See the adjacent SKILL.md for assumptions."""

import argparse
import json
import math
import sys
from pathlib import Path

TITLE = "Overnight vs Intraday Attribution"
FIELDS = ("previous_close", "opens", "closes")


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
    previous = start = num(d, "previous_close")
    opens, closes = vec(d, "opens"), vec(d, "closes")
    same(opens, closes)
    require(min([start] + opens + closes) > 0, "all prices must be positive")
    gaps, moves, overnight, intraday = [], [], 0, 0
    for o, c in zip(opens, closes):
        gaps.append(o / previous)
        moves.append(c / o)
        overnight += o - previous
        intraday += c - o
        previous = c
    biggest = max(range(len(gaps)), key=lambda i: abs(gaps[i] - 1))
    overnight_growth, intraday_growth = math.prod(gaps), math.prod(moves)
    return {
        "overnight_return": overnight_growth - 1,
        "intraday_return": intraday_growth - 1,
        "overnight_growth": overnight_growth,
        "intraday_growth": intraday_growth,
        "total_return": previous / start - 1,
        "overnight_points": overnight,
        "intraday_points": intraday,
        "largest_gap": gaps[biggest] - 1,
        "gap_session": biggest + 1,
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
