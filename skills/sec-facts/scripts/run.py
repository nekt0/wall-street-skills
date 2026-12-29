"""Standalone calculator for sec-facts. See the adjacent SKILL.md for assumptions."""

import argparse
import json
import math
import sys
from pathlib import Path

TITLE = "Point-in-time SEC facts"
FIELDS = ("company", "taxonomy", "tag", "unit", "start", "end", "as_of")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def number(value, key):
    require(type(value) in (float, int) and math.isfinite(value), f"{key} must be a finite number")
    return float(value)


def num(d, key):
    return number(d[key], key)


def calculate(d):
    from datetime import date

    def iso(x):
        require(
            isinstance(x, str) and len(x) == 10 and date.fromisoformat(x).isoformat() == x,
            "Use YYYY-MM-DD",
        )
        return x

    first = None if d["start"] is None else iso(d["start"])
    end, cutoff = iso(d["end"]), iso(d["as_of"])
    require(
        (first is None or first <= end) and end <= cutoff,
        "Check reporting period and filing cutoff",
    )
    node = d["company"]
    for k in ("facts", d["taxonomy"], d["tag"], "units", d["unit"]):
        require(
            isinstance(k, str) and isinstance(node, dict) and k in node,
            "Missing SEC field or unit " + str(k),
        )
        node = node[k]
    require(isinstance(node, list), "Expected a unit array")
    rows = []
    for row in node:
        require(isinstance(row, dict), "Malformed SEC record")
        if row.get("start") == first and row.get("end") == end and iso(row.get("filed")) <= cutoff:
            require("val" in row, "Missing SEC value")
            rows.append(row)
    require(rows, "No exact period and unit on record at this cutoff")
    rows.sort(key=lambda row: row["filed"])
    last = rows[-1]
    for day in (rows[0]["filed"], last["filed"]):
        require(
            len({num(row, "val") for row in rows if row["filed"] == day}) == 1,
            "Conflicting observations on the same filing date",
        )
    val = num(last, "val")
    return {
        "value": val,
        "unit": d["unit"],
        "filed": last["filed"],
        "form": last.get("form"),
        "accession": last.get("accn"),
        "available_rows": len(rows),
        "change_since_first": val - num(rows[0], "val"),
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
