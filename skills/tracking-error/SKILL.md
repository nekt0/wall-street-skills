---
name: tracking-error
description: "Measure active return consistency, annualized tracking error, information ratio and benchmark hit rate from matched return histories."
---

# Benchmark tracking error

## Prepare the inputs

Use at least two synchronized simple return observations, benchmark and portfolio on the same net or gross basis. Enter periods_per_year, for example 12 for monthly data.

Required fields are `returns`, `benchmark`, `periods_per_year`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Subtract benchmark returns period by period. Multiply the arithmetic active mean by frequency and sample standard deviation by its square root.

## Interpret the result

Show annual arithmetic active mean and tracking error separately. Report null information ratio when tracking error vanishes. A tie is not a win.

Arithmetic annualization is distinct from a compounded return gap. Serial dependence can invalidate square-root scaling.

If validation fails, surface the specific issue. Never replace missing observations with example values.
