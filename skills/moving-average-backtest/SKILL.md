---
name: moving-average-backtest
description: "Backtest a long-or-cash close versus moving average rule with next-open fills, fees on both sides and a buy-and-hold comparison."
---

# Next-open trend backtest

## Prepare the inputs

Align positive `opens` and `closes` oldest first on the same adjustment basis. Set `window` to at least 2 bars and `fee_bps` per buy or sell, with 10 meaning 0.10%. Include at least one bar beyond the window.

Required fields are `opens`, `closes`, `window`, `fee_bps`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Go fully long at the next open if the previous close exceeded its trailing simple mean including that close. Otherwise move to cash. Liquidate at the last close. Each fill multiplies wealth by one minus the fee.

## Interpret the result

Compare gross and net return with the corresponding buy-and-hold returns from the first tradable open. State the number of round trips and bars spent long.

Assumes exact fills, no spread or slippage, no taxes, no cash yield and fractional positions. Selecting the window on this sample creates selection bias.

If validation fails, surface the specific issue. Never replace missing observations with example values.
