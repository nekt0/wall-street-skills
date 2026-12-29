---
name: fill-reconciliation
description: "Compare broker fills against an internal blotter by execution ID. Use to identify missing or mismatched quantities, prices and fees for one instrument."
---

# Fill Reconciliation

## Prepare the inputs

Supply broker and ledger lists for the same asset, currency and cutoff. Each row has unique nonblank string id, signed nonzero qty, positive price and nonnegative cash fee. Buys have positive quantity.

Required fields are `broker`, `ledger`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Join by exact fill ID. Separate unmatched IDs from shared IDs with differing fields. Cash flow equals negative signed quantity times price minus fee. Compute broker totals less ledger totals.

## Interpret the result

List IDs unique to each side and mismatched fields by ID. Show signed quantity and cash deltas even when offsetting errors leave a zero net difference.

Use already-normalized units and deduplicated messages. Cancellations, corrections and multi-currency entries require a common representation before matching.

If validation fails, surface the specific issue. Never replace missing observations with example values.
