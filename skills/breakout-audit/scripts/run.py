"""Standalone calculator for breakout-audit. See the adjacent SKILL.md for assumptions."""

import argparse
import json
import math
import statistics
import sys
from pathlib import Path

TITLE = "Breakout Follow-Through"
FIELDS = ("closes", "lookback", "horizon")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def number(value, key):
    require(type(value) in (float, int) and math.isfinite(value), f"{key} must be a finite number")
    return float(value)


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
    from collections import deque

    prices = vec(d, "closes")
    window, horizon = integer(d, "lookback"), integer(d, "horizon")
    require(len(prices) > window + horizon and min(prices) > 0, "insufficient or invalid closes")
    highs, lows, changes, events, pending = deque(), deque(), [], [], []
    for i, p in enumerate(prices):
        for q in (highs, lows):
            while q and q[0] < i - window:
                q.popleft()
        if i >= window:
            side = int(p > prices[highs[0]]) - int(p < prices[lows[0]])
            if side and i + horizon < len(prices):
                events.append(i + 1)
                changes.append(side * (prices[i + horizon] / p - 1))
            elif side:
                pending.append(i + 1)
        while highs and prices[highs[-1]] <= p:
            highs.pop()
        while lows and prices[lows[-1]] >= p:
            lows.pop()
        highs.append(i)
        lows.append(i)
    n, wins = len(changes), sum(x > 0 for x in changes)
    return {
        "break_count": n + len(pending),
        "evaluated": n,
        "continued": wins,
        "continuation_rate": wins / n if n else None,
        "pending_bars": pending,
        "break_bars": events,
        "signed_returns": changes,
        "mean_signed_return": statistics.mean(changes) if n else None,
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
