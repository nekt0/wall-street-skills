---
name: trade-expectancy
description: "Evaluate a series of completed trades in cash and initial risk units. Use to separate hit rate, payoff asymmetry, fees and consecutive losses."
---

# Trade Log Expectancy

## Prepare the inputs

Supply chronological equal-length gross_pnl, total fees and initial_risk arrays in one currency. Risk is the original positive cash at risk for each completed trade.

Required fields are `gross_pnl`, `fees`, `initial_risk`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Subtract each trade's fees before classifying wins and losses. Divide by initial risk for R multiples. Profit factor uses gross winning cash divided by absolute losing cash after fees. A flat trade ends a losing streak.

## Interpret the result

Compare mean R, net cash per trade and win rate including flats. Name the worst loss streak. Profit factor is null with no losing cash.

Trade count does not capture concurrent exposure, holding period or changing capital. Treat any favorable sample as descriptive.

If validation fails, surface the specific issue. Never replace missing observations with example values.
