---
name: parametric-var
description: "Estimate normal-model value at risk and tail mean across a specified horizon from a single-period return mean and volatility."
---

# Gaussian value at risk

## Prepare the inputs

Give one-period arithmetic return `mean` and nonnegative standard deviation `volatility` as decimals, positive integer `periods`, positive `capital` in one currency and `confidence` strictly between 0.5 and 1.

Required fields are `mean`, `volatility`, `periods`, `capital`, `confidence`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Assume independent normal return increments. Scale mean by horizon and volatility by square root of horizon. Gaussian loss VaR equals z times horizon volatility minus horizon mean. Tail mean uses the normal density divided by the tail probability.

## Interpret the result

Report horizon, mean, standard deviation, VaR and expected shortfall in currency. Preserve signed losses. Check that the tail mean is at least the quantile up to numerical precision.

This linear approximation ignores compounding and can imply losses beyond capital. Fat tails, autocorrelation and nonlinear exposures can materially alter the loss distribution.

If validation fails, surface the specific issue. Never replace missing observations with example values.
