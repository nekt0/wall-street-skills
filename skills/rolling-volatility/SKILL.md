---
name: rolling-volatility
description: "Build a rolling annualized return-volatility series and place the latest estimate in its own historical distribution."
---

# Rolling realized volatility

## Prepare the inputs

Provide equally spaced decimal `returns` ordered oldest first. Use a `window` of at least two returns and a positive integer `periods_per_year` matched to the calendar.

Required fields are `returns`, `window`, `periods_per_year`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Compute the sample standard deviation of each complete trailing window. Multiply by the square root of periods per year. The empirical CDF counts the fraction of estimates less than or equal to the latest one.

## Interpret the result

State the observation frequency, latest annualized volatility, median and empirical percentile. Estimate zero corresponds to the window ending at input index window minus one.

Annualization assumes variance scales with time. Adjacent windows share observations, so the percentile is descriptive rather than a significance level.

If validation fails, surface the specific issue. Never replace missing observations with example values.
