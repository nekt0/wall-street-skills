---
name: sum-of-parts
description: "Value business units at separate operating multiples and reconcile the group equity residual. Use for multi-division businesses with different earnings profiles and central overhead."
---

# Sum of the Parts Valuation

## Prepare the inputs

Align at least two positive division_ebitda amounts with positive EV to EBITDA multiples. Supply unallocated annual central_cost, its overhead_multiple, signed net_debt and positive diluted shares. Use the same currency and earnings horizon.

Required fields are `division_ebitda`, `multiples`, `central_cost`, `overhead_multiple`, `net_debt`, `shares`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Multiply each division's EBITDA by its assigned multiple. Deduct the capitalized central costs once. Subtract group net debt, then divide by the share count. Express division weights before the central charge.

## Interpret the result

Show each division's value and percentage of gross operating value. Identify the largest contributors, central overhead drag and implied group EBITDA multiple where consolidated EBITDA is positive.

Remove intercompany transactions and avoid assigning the same overhead twice. Loss-making segments, minority holdings and shared assets require separate modeling.

If validation fails, surface the specific issue. Never replace missing observations with example values.
