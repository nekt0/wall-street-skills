---
name: factor-regression
description: "Estimate an asset’s beta, per-period alpha, residual volatility and explained variance against one aligned return factor."
---

# Single-factor attribution

## Prepare the inputs

Align `asset_excess` and `factor` by date, with at least three observations in decimal returns at the same frequency. For market beta subtract the same cash return from both raw series first.

Required fields are `asset_excess`, `factor`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Fit OLS with a constant. Beta is the centered cross-product divided by centered factor sum of squares. Residual volatility uses n − 2 degrees of freedom.

## Interpret the result

Give the intercept per observation period, slope, R² and residual standard deviation. R² is null for constant asset returns. Check that the factor varies and residuals average to zero.

Alpha depends on the chosen factor and sample. An omitted exposure can appear as skill. The regression provides no causal or significance test.

If validation fails, surface the specific issue. Never replace missing observations with example values.
