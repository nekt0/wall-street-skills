---
name: guidance-revision
description: "Compare old and new management guidance ranges for the same horizon. Quantify midpoint revisions, change in width and consensus position."
---

# Guidance range revisions

## Prepare the inputs

Use ordered old and new pairs [low, high] and the consensus value for the exact same forecast metric, basis, currency and fiscal period.

Required fields are `old`, `new`, `consensus`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Compute midpoints, range widths and signed changes. Compare the new midpoint to consensus, and mark consensus on a boundary as inside.

## Interpret the result

Distinguish a lower midpoint from a narrower range. Quote the new bounds, absolute revision and whether consensus sits above, inside or below them.

A midpoint is a calculation. Do not describe it as a management point forecast unless the source says so.

If validation fails, surface the specific issue. Never replace missing observations with example values.
