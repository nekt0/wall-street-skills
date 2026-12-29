---
name: regime-transitions
description: "Measure observed down, flat and up return-state transitions and the frequency of consecutive same-state observations."
---

# Market regime transitions

## Prepare the inputs

Use at least two chronological, equally spaced decimal `returns` and a nonnegative decimal `band`. Values from negative band to positive band inclusive are flat.

Required fields are `returns`, `band`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Classify each return as down, flat or up. Count adjacent state pairs and divide each row by the number of observed transitions originating in that state. Unobserved rows are null.

## Interpret the result

Use the returned state order for rows and columns. Give counts alongside frequencies for the most recent state and report the fraction of transitions that stayed in the same state.

The matrix is a sample description. Changing the flat band or sampling interval changes the states, and small row counts can produce extreme frequencies.

If validation fails, surface the specific issue. Never replace missing observations with example values.
