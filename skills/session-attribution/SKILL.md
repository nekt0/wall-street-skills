---
name: session-attribution
description: "Split a price path into overnight gaps and intraday moves. Use to quantify when a continuously held position gained or lost value."
---

# Overnight vs Intraday Attribution

## Prepare the inputs

Provide previous_close immediately before the first session and paired opens and closes in ascending session order. All prices must be positive and on the same adjustment basis.

Required fields are `previous_close`, `opens`, `closes`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Chain each open over the preceding close separately from each close over its open. Also sum point differences for one fixed unit. Multiply the two growth factors to recover the full-period growth factor.

## Interpret the result

Use point contributions for additive attribution and compounded returns for comparisons. Multiply the growth factors to reconcile very small values. Highlight the largest absolute opening gap and its one-based session index.

Missing sessions and inconsistent split or dividend adjustments can create artificial gaps. Separate leg returns exclude repeated entry and exit costs.

If validation fails, surface the specific issue. Never replace missing observations with example values.
