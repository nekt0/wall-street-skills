---
name: pairs-hedge
description: "Fit a two-asset price hedge on a calibration sample and score a held-out price pair against the historical spread."
---

# Pairs spread calibration

## Prepare the inputs

Use at least four aligned positive adjusted prices in `asset` and `hedge`, in the same currency and ordered oldest first. Reserve the last observation in both vectors for evaluation.

Required fields are `asset`, `hedge`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Regress asset price on a constant and hedge price using all but the last pair. The residual equals asset minus intercept minus slope times hedge. Scale the held-out residual by the sample standard deviation of the calibration residuals.

## Interpret the result

Report hedge units per asset unit, spread intercept, calibration scale and held-out z-score. If the training spread is effectively flat, the score is null.

The price slope depends on units. A good historical fit alone cannot demonstrate cointegration or a profitable mean-reverting spread.

If validation fails, surface the specific issue. Never replace missing observations with example values.
