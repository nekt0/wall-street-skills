---
name: debt-service-coverage
description: "Test scheduled principal and interest against cash available for debt service and a minimum DSCR. Use to find the tightest payment period and cash shortfalls."
---

# Debt Service Coverage

## Prepare the inputs

Align signed available_cash before debt service, scheduled principal and cash interest by payment period. Enter payments as nonnegative outflows and minimum_ratio as a positive multiple, such as 1.25.

Required fields are `available_cash`, `principal`, `interest`, `minimum_ratio`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Divide available cash by scheduled debt service. Measure cash headroom against the stated minimum ratio. Sum shortfalls on payment dates without carrying forward prior surplus.

## Interpret the result

List coverage and headroom for each period. Use one-based period indices for breaches. Zero-service periods have null coverage and are excluded from the minimum and covenant shortfall.

The loan agreement governs the definition of available cash, permitted adjustments, test frequency and cure rights.

If validation fails, surface the specific issue. Never replace missing observations with example values.
