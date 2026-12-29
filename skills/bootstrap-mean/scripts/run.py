"""Standalone calculator for bootstrap-mean. See the adjacent SKILL.md for assumptions."""

import argparse
import json
import math
import statistics
import sys
from pathlib import Path

TITLE = "Block bootstrap for the mean"
FIELDS = ("values", "block", "draws", "confidence", "seed")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def number(value, key):
    require(type(value) in (float, int) and math.isfinite(value), f"{key} must be a finite number")
    return float(value)


def num(d, key):
    return number(d[key], key)


def integer(d, key, minimum=1, maximum=100000):
    n = d[key]
    require(
        type(n) is int and minimum <= n <= maximum,
        f"{key} must be an integer in [{minimum}, {maximum}]",
    )
    return n


def vec(d, key, minimum=1):
    values = d[key]
    require(
        isinstance(values, list) and len(values) >= minimum,
        f"{key} must contain at least {minimum} values",
    )
    return [number(value, f"{key}[{i}]") for i, value in enumerate(values)]


def calculate(d):
    import random

    x, block = vec(d, "values", 3), integer(d, "block")
    draws, seed = integer(d, "draws", 100), integer(d, "seed", 0, 2147483647)
    n, c = len(x), num(d, "confidence")
    require(block < n and 0 < c < 1, "require block < n and 0 < confidence < 1")
    require(n * draws <= 20000000, "reduce draws or shorten the input series")
    rng, means = random.Random(seed), []
    for _ in range(draws):
        copied = []
        while len(copied) < n:
            start = int(rng.random() * n)
            size = min(block, n - len(copied))
            copied.extend(x[(start + j) % n] for j in range(size))
        means.append(statistics.fmean(copied))
    means.sort()

    def percentile(q):
        pos = (len(means) - 1) * q
        low = int(pos)
        return means[low] + (pos - low) * (means[math.ceil(pos)] - means[low])

    return {
        "mean": statistics.fmean(x),
        "lower": percentile((1 - c) / 2),
        "upper": percentile((1 + c) / 2),
        "bootstrap_se": statistics.stdev(means),
        "confidence": c,
        "seed": seed,
        "draws": draws,
        "block": block,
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
