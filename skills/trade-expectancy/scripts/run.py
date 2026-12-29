"""Standalone calculator for trade-expectancy. See the adjacent SKILL.md for assumptions."""

import argparse
import json
import math
import statistics
import sys
from pathlib import Path

TITLE = "Trade Log Expectancy"
FIELDS = ("gross_pnl", "fees", "initial_risk")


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
    gross, fees, risks = (vec(d, k) for k in ("gross_pnl", "fees", "initial_risk"))
    count = same(gross, fees, risks)
    require(min(fees) >= 0 and min(risks) > 0, "check fees and initial risk")
    net = [x - f for x, f in zip(gross, fees)]
    wins, losses = [x for x in net if x > 0], [-x for x in net if x < 0]
    streak = worst = 0
    for x in net:
        streak = streak + 1 if x < 0 else 0
        worst = max(worst, streak)
    multiples = [x / r for x, r in zip(net, risks)]
    return {
        "cash_total": sum(net),
        "mean_cash": statistics.mean(net),
        "mean_r": statistics.mean(multiples),
        "win_rate": len(wins) / count,
        "flat_count": count - len(wins) - len(losses),
        "profit_factor": sum(wins) / sum(losses) if losses else None,
        "max_losing_streak": worst,
        "r_multiples": multiples,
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
