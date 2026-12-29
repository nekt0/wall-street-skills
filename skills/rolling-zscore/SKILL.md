---
name: rolling-zscore
description: "Flag unusual observations in a time series by comparing each value strictly against the preceding window."
---

# Out-of-sample z-score

## Prepare the inputs

Use equally spaced `values` in chronological order, a trailing `window` of at least two observations, and a positive absolute `threshold` in standard deviations. Supply at least one observation after warm-up.

Required fields are `values`, `window`, `threshold`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

For each observation after warm-up, subtract the mean of the previous window and divide by its sample standard deviation. Include threshold equality when flagging either sign.

## Interpret the result

Report the latest score, its reference mean and scale, and the zero-based indices of flagged observations. If a reference window is flat, report that score as undefined.

A high absolute score need not reverse. Regime changes and stale data can both cause clusters of flags.

If validation fails, surface the specific issue. Never replace missing observations with example values.
