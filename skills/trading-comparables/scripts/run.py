"""Standalone calculator for trading-comparables. See the adjacent SKILL.md for assumptions."""

import argparse
import json
import math
import statistics
import sys
from pathlib import Path

TITLE = "Peer Multiple Valuation"
FIELDS = ("peer_ev", "peer_ebitda", "target_ebitda", "net_debt", "shares")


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
    values, profits = vec(d, "peer_ev", 3), vec(d, "peer_ebitda", 3)
    same(values, profits)
    target, debt, shares = num(d, "target_ebitda"), num(d, "net_debt"), num(d, "shares")
    require(target > 0 and shares > 0, "Require positive target EBITDA and share count")
    pairs = list(zip(values, profits))
    excluded = [i for i, (v, e) in enumerate(pairs, 1) if min(v, e) <= 0]
    multiples = [v / e for v, e in pairs if min(v, e) > 0]
    require(len(multiples) >= 3, "Need at least three peers with positive EV and EBITDA")
    q = statistics.quantiles(multiples, n=4, method="inclusive")
    ev = [x * target for x in q]
    equity = [x - debt for x in ev]
    return {
        "excluded_peers": excluded,
        "valid_peers": len(multiples),
        "multiple_range": q,
        "ev_range": ev,
        "equity_range": equity,
        "per_share_range": [x / shares for x in equity],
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
