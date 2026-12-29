---
name: event-study
description: "Measure cumulative abnormal return and buy-and-hold abnormal return around one dated earnings release or market event."
---

# Market-adjusted event study

## Prepare the inputs

Align `asset` and `market` simple decimal returns. Set zero-based `event_index` to the first interval exposed to the news, and `before` and `after` to nonnegative counts of surrounding intervals.

Required fields are `asset`, `market`, `event_index`, `before`, `after`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Within the inclusive window, sum asset return minus market return for CAR. For BHAR, subtract the benchmark’s compounded return from the asset’s compounded return.

## Interpret the result

Report the window bounds and event-period residual. Distinguish additive CAR from compounded BHAR and explain any material gap by the path of returns.

This market-adjusted model assumes unit beta and zero alpha. Other announcements or a mismatched market index can confound the result.

If validation fails, surface the specific issue. Never replace missing observations with example values.
