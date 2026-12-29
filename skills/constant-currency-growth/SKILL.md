---
name: constant-currency-growth
description: "Separate local revenue changes from currency translation effects across regions. Use when management discusses growth at constant exchange rates."
---

# Constant Currency Growth

## Prepare the inputs

Pass nonnegative prior_local and current_local sales in each region's own currency, with prior_fx and current_fx as positive reporting currency per local currency unit. Align all four lists and use consistent period-average rates and scales.

Required fields are `prior_local`, `current_local`, `prior_fx`, `current_fx`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Translate current sales twice, once at prior rates and once at current rates. Compare both totals with prior reported sales. Allocate the interaction between revenue and FX to translation.

## Interpret the result

Show both growth rates against the same base. Report the absolute translation by region and the difference between actual growth and constant growth in percentage points.

Translation effects exclude transaction exposure and hedge settlements. Local growth may reflect pricing and acquisitions.

If validation fails, surface the specific issue. Never replace missing observations with example values.
