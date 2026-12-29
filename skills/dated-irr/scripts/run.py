"""Standalone calculator for dated-irr. See the adjacent SKILL.md for assumptions."""

import argparse
import json
import math
import sys
from pathlib import Path

TITLE = "Money-weighted return on dated flows"
FIELDS = ("dates", "flows")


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
    from datetime import date

    flows = vec(d, "flows", 2)
    require(
        isinstance(d["dates"], list) and all(isinstance(x, str) for x in d["dates"]),
        "Pass date strings",
    )
    dates = [date.fromisoformat(x) for x in d["dates"]]
    same(flows, dates)
    require(all(x < y for x, y in zip(dates, dates[1:])), "Dates must be strictly increasing")
    signs = [v > 0 for v in flows if v]
    require(
        flows[0] < 0 < flows[-1] and signs == sorted(signs),
        "Need negative contributions followed by positive receipts",
    )
    t = [(x - dates[0]).days / 365 for x in dates]

    def npv(log_rate):
        shift = max(0, -t[-1] * log_rate)
        return math.fsum(v * math.exp(-a * log_rate - shift) for v, a in zip(flows, t))

    lo, hi = -30.0, 30.0
    require(npv(lo) >= 0 >= npv(hi), "Return outside supported range")
    for _ in range(100):
        mid = (lo + hi) / 2
        if npv(mid) > 0:
            lo = mid
        else:
            hi = mid
    return {
        "annual_irr": math.expm1((lo + hi) / 2),
        "days": (dates[-1] - dates[0]).days,
        "net_gain": sum(flows),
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
