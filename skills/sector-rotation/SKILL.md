---
name: sector-rotation
description: "Rank sector returns versus a common benchmark over two consecutive intervals and identify leadership changes with average ranks for ties."
---

# Sector leadership changes

## Prepare the inputs

Provide unique sectors, aligned prior and recent decimal returns, and two benchmark returns in chronological order. Compare the same return type and equal-length windows.

Required fields are `sectors`, `prior`, `recent`, `benchmark`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Rank each cross-section from highest to lowest with average ranks for ties. Positive rank gain means a move toward first. A new leader goes from at or below benchmark to above it.

## Interpret the result

Show each sector's current excess return and change in rank. Separate a better rank from actual outperformance.

The result is descriptive and can be dominated by one large constituent or different index construction rules.

If validation fails, surface the specific issue. Never replace missing observations with example values.
