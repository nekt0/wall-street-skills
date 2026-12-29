---
name: max-drawdown
description: "Locate the largest peak-to-trough decline on an equity curve and measure the recovery time and outstanding drawdown."
---

# Drawdown and recovery

## Prepare the inputs

Pass `equity` as two or more positive observations of fund NAV or cumulative wealth, ordered oldest first and adjusted for deposits and withdrawals. Include starting capital.

Required fields are `equity`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Track the most recent high-water mark. Keep the first deepest relative loss and find the first subsequent recovery to that peak. Indices start at zero and drawdowns are positive loss fractions.

## Interpret the result

Identify the peak, trough and recovery indices. A null recovery means the prior peak remains unrecovered after that trough. In this case duration is measured through the last input. A monotone path has zero duration.

Sampling frequency matters. Closing observations can miss a deeper intraday decline, and unadjusted cash flows distort both the peak and recovery.

If validation fails, surface the specific issue. Never replace missing observations with example values.
