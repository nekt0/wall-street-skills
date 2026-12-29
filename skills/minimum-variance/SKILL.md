---
name: minimum-variance
description: "Find the lowest-volatility long-only mix of two assets under a specified correlation and compare it with a 50/50 allocation."
---

# Two-asset minimum variance

## Prepare the inputs

Supply positive decimal standard deviations vol_a and vol_b from the same horizon, and a correlation in [−1, 1].

Required fields are `vol_a`, `vol_b`, `correlation`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Minimize the two-asset variance quadratic. Clamp the unconstrained weight to the long-only interval. Equal volatility and perfect positive correlation leave all weights equivalent.

## Interpret the result

Compare the constrained result and equal-weight volatility. Explain a boundary allocation or nonunique solution. Retain the original volatility horizon.

The objective contains no return assumption or transaction cost. Estimated correlations can shift materially.

If validation fails, surface the specific issue. Never replace missing observations with example values.
