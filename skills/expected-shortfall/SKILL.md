---
name: expected-shortfall
description: "Average the worst empirical portfolio losses over an exact tail probability, including fractional weight on a boundary observation."
---

# Historical expected shortfall

## Prepare the inputs

Pass at least two same-horizon decimal portfolio `returns`, positive `capital` in a single currency and `confidence` strictly between 0.5 and 1.

Required fields are `returns`, `capital`, `confidence`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Sort negated returns from worst loss to best. Average the largest n times (1 − confidence) observations. Include the proportional part of the next observation if the desired tail count is fractional.

## Interpret the result

Give expected shortfall in currency and as a fraction of capital alongside the effective tail count and worst loss. A tail count below one uses only the worst observation.

This empirical tail average includes fractional mass at the boundary. Conditioning only on losses strictly beyond a VaR cutoff can yield different results in discrete samples.

If validation fails, surface the specific issue. Never replace missing observations with example values.
