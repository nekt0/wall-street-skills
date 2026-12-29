---
name: earnings-quality
description: "Compare reported profit with operating cash, asset-scaled accruals and post-investment cash generation over time. Use to investigate a profit and cash divergence."
---

# Earnings Quality Review

## Prepare the inputs

Supply chronological income, operating_cash and positive cash capex outlays for at least two equal periods. Provide assets at each boundary, including the opening balance, in the same currency scale.

Required fields are `income`, `operating_cash`, `capex`, `assets`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Scale income less operating cash by average period assets. Compute operating cash less cash capex as a simple free cash measure. Divide operating cash by positive net income only.

## Interpret the result

Identify the period with the largest positive accrual ratio, if any. Compare the sequence of cash conversions with the cumulative income and cash gap. Report null conversion for losses or zero income.

Working capital seasonality, stock compensation and acquisitions can move these measures without implying misstatement.

If validation fails, surface the specific issue. Never replace missing observations with example values.
