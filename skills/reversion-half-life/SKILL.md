---
name: reversion-half-life
description: "Estimate AR(1) persistence, equilibrium and shock half-life for a spread, including oscillating and nonstationary cases."
---

# Mean-reversion half-life

## Prepare the inputs

Use at least four equally spaced `spread` observations in chronological order. Supply levels of the candidate mean-reverting process, such as a precomputed hedge spread.

Required fields are `spread`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Fit current spread on a constant and its one-period lag. For nonzero persistence inside the unit circle, divide log(0.5) by log of absolute persistence to measure decay in magnitude.

## Interpret the result

Report the lag coefficient and status. Negative stationary persistence alternates sign. Zero persistence erases the shock by the next observation. If magnitude reaches one or above, report both equilibrium and half-life as undefined.

A short historical AR fit is sensitive to breaks and finite-sample bias. This calculation is not a formal stationarity test.

If validation fails, surface the specific issue. Never replace missing observations with example values.
