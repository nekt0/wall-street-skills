"""Standalone calculator for sector-rotation. See the adjacent SKILL.md for assumptions."""

import argparse
import json
import math
import sys
from pathlib import Path

TITLE = "Sector leadership changes"
FIELDS = ("sectors", "prior", "recent", "benchmark")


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
    names = d["sectors"]
    a, b, bench = vec(d, "prior", 2), vec(d, "recent", 2), vec(d, "benchmark")
    require(
        isinstance(names, list)
        and all(isinstance(s, str) and s.strip() for s in names)
        and len(set(names)) == len(names),
        "Unique sector names required",
    )
    same(names, a, b)
    require(
        len(bench) == 2 and min(a + b + bench) >= -1, "Use two benchmarks and valid simple returns"
    )

    def ranks(x):
        from collections import Counter

        out, offset = {}, 0
        for v, n in sorted(Counter(x).items(), reverse=True):
            out[v] = offset + (n + 1) / 2
            offset += n
        return [out[z] for z in x]

    r, s = ranks(a), ranks(b)
    detail = [
        {"sector": name, "rank": j, "rank_gain": i - j, "excess": y - bench[1]}
        for name, i, j, y in zip(names, r, s, b)
    ]
    return {
        "ranking": sorted(detail, key=lambda z: z["rank"]),
        "largest_rank_gain": max(i - j for i, j in zip(r, s)),
        "new_leaders": sum(x <= bench[0] and y > bench[1] for x, y in zip(a, b)),
        "recent_outperformers": sum(y > bench[1] for y in b),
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
