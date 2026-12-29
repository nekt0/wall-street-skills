---
name: bracket-replay
description: "Replay a long trade with a fixed stop and profit target on OHLC bars. Use to bound ambiguous exits and account for opening gaps."
---

# Stop and Target Replay

## Prepare the inputs

Use a positive long entry already held before the first supplied bar. Place stop below entry and target above entry. Pass open, high, low and close arrays in time order.

Required fields are `entry`, `stop`, `target`, `open`, `high`, `low`, `close`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Check each open first. A gap through either level exits at the opening price. Then inspect the bar range. If both levels trade inside one bar without an opening trigger, return both possible exits. Mark a still-open trade at the last close.

## Interpret the result

Report status, one-based bar index and both return bounds. When status is marked, state that the trade remains open. Obtain finer data to resolve a two-level bar.

Intrabar triggers assume exact fills at the level. Real stops can slip and a touched limit can remain unfilled.

If validation fails, surface the specific issue. Never replace missing observations with example values.
