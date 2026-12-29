---
name: hac-mean
description: "Measure uncertainty in average returns or factor spreads with a Bartlett-weighted autocorrelation-robust standard error."
---

# Newey–West mean uncertainty

## Prepare the inputs

Provide at least three equally spaced `values`, usually decimal excess returns, and a nonnegative integer `lags` below sample size. Choose a lag horizon before inspecting the test statistic.

Required fields are `values`, `lags`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Center the observations. Use autocovariances with denominator n and Bartlett weights 1 − k/(lags + 1). Divide the long-run variance estimate by n before taking its square root. No small-sample correction is applied.

## Interpret the result

Compare the HAC standard error with the independent-observation standard error computed using the same denominator. The HAC t-statistic tests mean zero and is null when its scale vanishes.

This asymptotic estimate is unstable in short samples. A large statistic found after screening many signals still needs a multiple-testing adjustment.

If validation fails, surface the specific issue. Never replace missing observations with example values.
