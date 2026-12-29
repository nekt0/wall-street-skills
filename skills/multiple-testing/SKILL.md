---
name: multiple-testing
description: "Adjust p-values from a family of trading signal tests using the Benjamini–Hochberg procedure and compare discoveries with raw screening."
---

# False discovery control

## Prepare the inputs

Provide the complete family of `p_values` between zero and one and a preselected false discovery rate `level` strictly between zero and one. Include failed candidates as well as winners.

Required fields are `p_values`, `level`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Sort the p-values, multiply each by the number of tests divided by its one-based rank, take the suffix minimum capped at one, and restore input order.

## Interpret the result

Compare counts passing the raw and adjusted thresholds. Report retained zero-based indices with their adjusted p-values, counting equality as a pass.

This procedure relies on valid p-values and independence or suitable positive dependence. It cannot repair data leakage or restore omitted trials.

If validation fails, surface the specific issue. Never replace missing observations with example values.
