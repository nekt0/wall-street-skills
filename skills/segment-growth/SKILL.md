---
name: segment-growth
description: "Attribute consolidated revenue growth to business segments and consolidation adjustments. Use to distinguish a large growth driver from a fast-growing small unit."
---

# Segment Revenue Attribution

## Prepare the inputs

Align prior and current nonnegative segment sales by index. Provide two signed adjustments for eliminations and other corporate items, plus reported consolidated revenues, prior then current. Use the same reporting units.

Required fields are `prior`, `current`, `adjustments`, `reported`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Divide each segment change and the change in adjustments by prior reported sales. Reconcile both period totals and their difference to reported revenue.

## Interpret the result

Map each result back to the source segment. Give contributions in percentage points, flag any reconciliation gaps and distinguish a new unit with null growth from a flat unit.

Restate predecessor periods for reclassified segments. Acquisitions change reported mix even with no organic growth.

If validation fails, surface the specific issue. Never replace missing observations with example values.
