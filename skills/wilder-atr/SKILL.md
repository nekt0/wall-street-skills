---
name: wilder-atr
description: "Measure gap-aware trading ranges from high, low and close bars. Use for a Wilder-smoothed ATR path with explicit warm-up."
---

# Wilder Average True Range

## Prepare the inputs

Supply previous_close from the preceding bar and equal-length high, low and close arrays in chronological order. Set period to the number of bars in the initial average.

Required fields are `previous_close`, `high`, `low`, `close`, `period`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

For each bar take the greater of its high and prior close minus the smaller of its low and prior close. Seed ATR with the mean of the first period ranges and smooth with weight one over period thereafter.

## Interpret the result

State the latest ATR in price units, its ratio to the last close and the warm-up length. Align the first atr_path value with bar period, counting from one.

The supplied prior close controls the first range. Libraries that seed from the first high minus low may differ. ATR conveys no direction.

If validation fails, surface the specific issue. Never replace missing observations with example values.
