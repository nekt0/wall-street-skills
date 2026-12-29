---
name: walk-forward-split
description: "Generate chronological expanding training windows and disjoint test windows with a gap to reduce label overlap."
---

# Walk-forward validation folds

## Prepare the inputs

Set integer `observations` for the number of ordered, equally spaced rows, `initial_train` for the initial training count, `gap` for excluded rows before each test, and `test_size` for each complete test block.

Required fields are `observations`, `initial_train`, `gap`, `test_size`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Start training at row zero and advance its exclusive stop by one test block per fold. Insert the gap before each test. Keep only full test blocks, using zero-based half-open ranges throughout.

## Interpret the result

List the train and test ranges, unique tested rows and unused tail. Check that the last label in each training window is known before the first validation decision.

The gap only removes rows. Fit transformations inside each training window and choose a gap that accounts for forward label length and data release latency.

If validation fails, surface the specific issue. Never replace missing observations with example values.
