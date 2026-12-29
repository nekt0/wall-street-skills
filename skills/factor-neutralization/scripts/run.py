"""Standalone calculator for factor-neutralization. See the adjacent SKILL.md for assumptions."""

import argparse
import json
import math
import statistics
import sys
from pathlib import Path

TITLE = "Sector-neutral signals"
FIELDS = ("scores", "groups")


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
    x, labels = vec(d, "scores", 2), d["groups"]
    require(
        isinstance(labels, list) and all(isinstance(v, str) and v.strip() for v in labels),
        "groups must be a list of nonempty strings",
    )
    same(x, labels)
    groups = {}
    for value, label in zip(x, labels):
        groups.setdefault(label.strip(), []).append(value)
    means = {g: statistics.fmean(v) if min(v) != max(v) else v[0] for g, v in groups.items()}
    return {
        "neutral_scores": [value - means[g.strip()] for value, g in zip(x, labels)],
        "groups_count": len(groups),
        "group_means": means,
        "singletons": sum(len(v) == 1 for v in groups.values()),
        "flat_groups": [g for g, v in groups.items() if min(v) == max(v)],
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
