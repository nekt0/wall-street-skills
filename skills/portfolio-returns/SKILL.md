---
name: portfolio-returns
description: "Compare a fixed-weight rebalanced portfolio with buy-and-hold on the same asset return panel. Show cumulative wealth, ending weights and one-way turnover."
---

# Rebalanced and drifting portfolios

## Prepare the inputs

Provide long-only weights summing to one and chronological rows of simple decimal returns, one column per asset in matching order. Use the same return interval and currency.

Required fields are `weights`, `returns`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Start each strategy at unit wealth. Restore target weights before each period after the first. Sum half the absolute weight changes between periods, excluding an end-of-sample reset.

## Interpret the result

Compare the wealth paths and ending buy-and-hold weights. Explain the cost-free performance gap alongside the turnover required to achieve it.

Daily and monthly resets give different results. The model assumes fractional units and ignores implementation costs and taxes.

If validation fails, surface the specific issue. Never replace missing observations with example values.
