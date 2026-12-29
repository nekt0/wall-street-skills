---
name: balance-sheet-check
description: "Reconcile assets to liabilities and equity and quantify short-term liquidity. Use to check a balance sheet transcription before modeling."
---

# Balance Sheet Check

## Prepare the inputs

Use one consolidated reporting date and one currency scale. Pass total assets, total liabilities and total equity including noncontrolling interests. Enter cash, short investments and collectible current receivables as quick_assets. Set tolerance in money units.

Required fields are `assets`, `liabilities`, `equity`, `current_assets`, `current_liabilities`, `quick_assets`, `tolerance`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Subtract liabilities and equity from assets. Compare the absolute difference with tolerance. Divide current assets and quick assets separately by current liabilities.

## Interpret the result

Give the signed difference and whether it falls within tolerance. Compare working capital with the quick ratio. A null ratio means no current liabilities.

A balanced statement may still misclassify assets. Check restricted cash and the current portion of debt against the filing.

If validation fails, surface the specific issue. Never replace missing observations with example values.
