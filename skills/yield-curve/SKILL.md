---
name: yield-curve
description: "Measure 2-year, 5-year and 10-year rate moves, the 2s10s slope and the 2s5s10s butterfly across two snapshots."
---

# Yield curve shifts

## Prepare the inputs

Pass before and after in fixed [2Y, 5Y, 10Y] maturity order. Supply yields as decimals from a common rate convention, issuer and observation time.

Required fields are `before`, `after`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Express changes in basis points. Slope equals ten-year minus two-year. Butterfly equals twice the five-year yield minus the two outer yields.

## Interpret the result

Quote each tenor move, slope change and whether the curve crossed zero. Distinguish steepening from a positive slope.

Three tenors do not describe the entire curve. These readings cannot establish a recession forecast.

If validation fails, surface the specific issue. Never replace missing observations with example values.
