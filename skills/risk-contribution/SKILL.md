---
name: risk-contribution
description: "Decompose historical portfolio volatility into signed asset contributions using aligned returns. Use to see which holdings dominate realized risk."
---

# Asset risk contributions

## Prepare the inputs

Pass weights summing to one and a time-by-asset matrix of decimal returns. Align dates and columns. Enter periods_per_year for the sampling interval.

Required fields are `weights`, `returns`, `periods_per_year`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

For each asset, multiply its weight by its sample covariance with the portfolio and divide by portfolio sample volatility. Annualize all contributions by the square root of frequency.

## Interpret the result

Match signed contributions to the original asset order. They sum to annual volatility. A negative component offsets some other risk in this sample.

Holding weights are fixed. A short history or a regime change can make the decomposition unstable.

If validation fails, surface the specific issue. Never replace missing observations with example values.
