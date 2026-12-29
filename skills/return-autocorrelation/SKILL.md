---
name: return-autocorrelation
description: "Estimate the autocorrelation function of a return series and identify the strongest absolute lag in a specified range."
---

# Lagged return dependence

## Prepare the inputs

Use a chronological `returns` vector of at least three equally spaced decimal returns. Set `max_lag` from one to the sample length minus two.

Required fields are `returns`, `max_lag`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Subtract the full-sample mean. At each lag divide the sum of lagged cross-products by the full centered sum of squares, following the NIST autocorrelation convention.

## Interpret the result

The first ACF entry is lag one. State the strongest absolute lag and its sign, with the remaining number of pairs at that lag. Equal magnitudes favor the earliest lag.

Overlapping holding periods mechanically induce dependence. Searching many lags can make a random fluctuation look important.

If validation fails, surface the specific issue. Never replace missing observations with example values.
