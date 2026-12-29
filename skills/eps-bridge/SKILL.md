---
name: eps-bridge
description: "Separate changes in basic earnings per share into common earnings and weighted share count effects. Use to investigate apparent EPS gains after share repurchases."
---

# Basic EPS Bridge

## Prepare the inputs

Pass prior and current common_income attributable to ordinary shareholders and weighted_shares for basic EPS. Use the same scale for currency and shares, and restate prior shares for splits.

Required fields are `common_income`, `weighted_shares`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

First change common earnings at prior weighted shares, then replace prior shares with current shares. The second step captures the interaction. Compute growth only when prior EPS was positive.

## Interpret the result

Show each contribution in currency per share and tie their sum to the EPS change. If EPS crosses zero, emphasize the absolute change.

Weighted share changes can include compensation, issuance and timing effects. This bridge cannot isolate buybacks without a share roll-forward.

If validation fails, surface the specific issue. Never replace missing observations with example values.
