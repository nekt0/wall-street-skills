"""Standalone calculator for portfolio-returns. See the adjacent SKILL.md for assumptions."""

import argparse
import json
import math
import sys
from pathlib import Path

TITLE = "Rebalanced and drifting portfolios"
FIELDS = ("weights", "returns")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def number(value, key):
    require(type(value) in (float, int) and math.isfinite(value), f"{key} must be a finite number")
    return float(value)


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
    w = vec(d, "weights")
    require(min(w) >= 0 and math.isclose(sum(w), 1), "Use long-only weights summing to one")
    panel = d["returns"]
    require(isinstance(panel, list) and panel, "A chronological return matrix is required")
    hold = w[:]
    paths, drift = [], w
    reb, traded = 1, 0
    for row in panel:
        r = vec({"returns": row}, "returns")
        same(w, r)
        require(min(r) >= -1, "A return cannot be below -100%")
        traded += sum(abs(x - y) for x, y in zip(w, drift)) / 2
        hold = [a * (1 + b) for a, b in zip(hold, r)]
        end = [a * (1 + b) for a, b in zip(w, r)]
        require(min(sum(end), sum(hold)) > 0, "Portfolio lost all wealth")
        reb *= sum(end)
        drift = [v / sum(end) for v in end]
        paths.append([reb, sum(hold)])
    total = sum(hold)
    return {
        "rebalanced_return": reb - 1,
        "buy_hold_return": total - 1,
        "one_way_turnover": traded,
        "ending_buy_hold_weights": [v / total for v in hold],
        "wealth_rebalanced_then_hold": paths,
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
