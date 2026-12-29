---
name: historical-var
description: "Measure an empirical portfolio-loss quantile from observed returns, including how many historical losses strictly exceeded the cutoff."
---

# Historical value at risk

## Prepare the inputs

Provide at least two decimal portfolio `returns` measured over the target risk horizon, positive current `capital` in one currency and `confidence` strictly between 0.5 and 1.

Required fields are `returns`, `capital`, `confidence`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Negate each return to express loss as positive, sort losses ascending and take the one-based ceiling of confidence times sample size. Scale that loss fraction by current capital.

## Interpret the result

Quote the horizon, rank, sample size, cutoff and number of strict exceedances. A negative cutoff represents a gain. If the rank is the last observation, emphasize the limited tail resolution.

The empirical quantile is sensitive to sample choice and ties. It says nothing about how severe an exceedance may be.

If validation fails, surface the specific issue. Never replace missing observations with example values.
