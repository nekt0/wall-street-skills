---
name: breakout-audit
description: "Check how often prior-channel breaks were followed by continuation. Use for close-to-close event studies of upside and downside breaks."
---

# Breakout Follow-Through

## Prepare the inputs

Pass chronological positive closes, a lookback in bars and a positive forward horizon in bars. Include at least lookback plus horizon plus one observations.

Required fields are `closes`, `lookback`, `horizon`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Identify closes strictly beyond the range of the prior lookback closes. Sign the horizon return positively for an upside break and negate it for a downside break. Keep recent events lacking a full horizon separate.

## Interpret the result

State how many events were evaluable and how many continued in the breakout direction. Quote the signed mean and list pending events separately. Empty samples yield null summary rates.

Overlapping horizons are dependent. These event returns start at the signal close and do not represent executable trade P&L.

If validation fails, surface the specific issue. Never replace missing observations with example values.
