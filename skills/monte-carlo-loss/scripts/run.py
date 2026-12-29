"""Standalone calculator for monte-carlo-loss. See the adjacent SKILL.md for assumptions."""

import argparse
import json
import math
import statistics
import sys
from pathlib import Path

TITLE = "Simulated terminal loss"
FIELDS = ("capital", "annual_log_mean", "annual_vol", "years", "paths", "seed")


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


def calculate(d):
    import random

    value, horizon = num(d, "capital"), num(d, "years")
    drift, sigma = num(d, "annual_log_mean"), num(d, "annual_vol")
    n, seed = integer(d, "paths", 100), integer(d, "seed", 0, 2147483647)
    require(
        value > 0 and horizon > 0 and sigma > 0 and n % 2 == 0,
        "require positive scale inputs and an even path count",
    )
    mu, sd = horizon * drift, math.sqrt(horizon) * sigma
    require(
        sd > 0 and abs(mu) + 10 * sd + sd * sd / 2 < 600,
        "horizon or return scale outside simulation range",
    )
    rng, normal = random.Random(seed), statistics.NormalDist()
    losses = []
    for _ in range(n // 2):
        innovation = sd * normal.inv_cdf(max(1e-16, rng.random()))
        for sign in (-1, 1):
            losses.append(-value * math.expm1(mu + sign * innovation))
    losses.sort(reverse=True)
    whole, remainder = divmod(n, 20)
    tail = (math.fsum(losses[:whole]) + remainder / 20 * losses[whole]) / (n / 20)
    return {
        "paths": n,
        "seed": seed,
        "probability_of_loss": sum(v > 0 for v in losses) / n,
        "theoretical_loss_probability": normal.cdf(-mu / sd),
        "mean_wealth": value - statistics.fmean(losses),
        "theoretical_mean_wealth": value * math.exp(mu + sd * sd / 2),
        "var_95_amount": losses[whole],
        "es_95_amount": tail,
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
