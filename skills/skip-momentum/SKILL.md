---
name: skip-momentum
description: "Separate earlier price momentum from the most recent return by excluding a specified number of trailing periods."
---

# Momentum with a skip period

## Prepare the inputs

Use positive adjusted `prices` oldest first, one per regular interval, with at least `lookback` + 1 observations. `lookback` counts all intervals, including the trailing `skip` intervals to exclude. Use 12 and 1 for monthly 12-minus-1 momentum.

Required fields are `prices`, `lookback`, `skip`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Divide the price at the end of the formation window by its starting price and subtract one. Compute the excluded and full compounded returns separately.

## Interpret the result

Label the frequency and the zero-based formation start and end. Reconcile the full gross growth factor to the product of formation and skipped gross growth.

This measures one series. A cross-sectional momentum portfolio also needs a point-in-time universe, weighting rules and a rebalance schedule.

If validation fails, surface the specific issue. Never replace missing observations with example values.
