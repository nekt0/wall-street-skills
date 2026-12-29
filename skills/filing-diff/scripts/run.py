"""Standalone calculator for filing-diff. See the adjacent SKILL.md for assumptions."""

import argparse
import json
import math
import sys
from pathlib import Path

TITLE = "Disclosure change review"
FIELDS = ("old", "new")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def calculate(d):
    from collections import Counter

    def normalize(x):
        require(
            isinstance(x, list) and x and all(isinstance(t, str) and t.strip() for t in x),
            "Use arrays of nonempty paragraphs",
        )
        return [" ".join(t.split()) for t in x]

    a, b = normalize(d["old"]), normalize(d["new"])

    def excess(rows, other):
        left = Counter(other)
        out = []
        for i, t in enumerate(rows, 1):
            if left[t]:
                left[t] -= 1
            else:
                out.append({"paragraph": i, "text": t})
        return out

    added, removed = excess(b, a), excess(a, b)
    return {
        "added": added,
        "removed": removed,
        "added_count": len(added),
        "removed_count": len(removed),
        "unchanged_count": len(a) - len(removed),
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
