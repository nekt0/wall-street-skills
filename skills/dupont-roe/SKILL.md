---
name: dupont-roe
description: "Decompose common shareholder ROE into margin, asset turnover and leverage. Use to explain whether returns depend on operating efficiency or financial leverage."
---

# DuPont Return on Equity

## Prepare the inputs

Use positive sales and signed common_income for one period. Pass positive opening and closing assets and common_equity in the same monetary units. Deduct preferred dividends from common income as appropriate.

Required fields are `sales`, `common_income`, `assets`, `common_equity`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Use the arithmetic mean of each balance pair. Multiply common income margin by asset turnover and average assets divided by average common equity. Reconcile to common income divided by average equity.

## Interpret the result

Show margin, turnover, the equity multiplier and their product. Keep turnover and returns on the supplied period basis. Compare the product with direct ROE.

Large buybacks can inflate leverage. Two balances may poorly represent capital employed throughout a volatile period.

If validation fails, surface the specific issue. Never replace missing observations with example values.
