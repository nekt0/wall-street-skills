---
name: fixed-asset-bridge
description: "Rebuild net property, plant and equipment from additions, depreciation, disposals and impairments. Use to explain the gap between additions and cash capex."
---

# Fixed Asset Roll-Forward

## Prepare the inputs

Supply opening and closing net asset balances, gross additions, depreciation, disposed_book_value, impairment and cash_capex as nonnegative amounts. Use other for signed FX, transfers and revaluations. Match the reporting units throughout.

Required fields are `opening`, `additions`, `depreciation`, `disposed_book_value`, `impairment`, `other`, `closing`, `cash_capex`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Add capitalized additions and signed other changes to opening net assets, then subtract depreciation, impairments and net carrying value of disposals. Compare additions to cash capex separately.

## Interpret the result

Reconcile net assets and report the difference between additions and cash capex. Divide additions by depreciation to quantify replacement spending, leaving the multiple null at zero depreciation.

Use the disposed asset's carrying value rather than sale proceeds. Timing, acquisitions and noncash additions can all separate recorded additions from cash spending.

If validation fails, surface the specific issue. Never replace missing observations with example values.
