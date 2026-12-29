---
name: dated-irr
description: "Calculate an annual money-weighted return for irregular contributions followed by distributions using actual days and a 365-day denominator."
---

# Money-weighted return on dated flows

## Prepare the inputs

Give strictly increasing ISO dates (YYYY-MM-DD) and investor-perspective currency flows. Contributions are negative, receipts positive. Include the final holding value once, as a receipt. Only one change of sign is supported.

Required fields are `dates`, `flows`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Solve for the discount rate where present value is zero using bisection on log gross return. Normalize exponentials at each step. Reject ambiguous alternating flow signs.

## Interpret the result

Report annualized IRR, elapsed days and undiscounted net gain. Distinguish an annualized short holding period from realized dollar performance.

One sign change rules out multiple IRRs but also excludes some real investor histories. Do not silently drop cash flows to fit the model.

If validation fails, surface the specific issue. Never replace missing observations with example values.
