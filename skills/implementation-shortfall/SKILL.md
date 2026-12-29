---
name: implementation-shortfall
description: "Break an order's total cost into decision delay, execution slippage, missed quantity and fees. Use with a completed or partially filled order and a final valuation mark."
---

# Implementation Shortfall

## Prepare the inputs

Set side to buy or sell. Supply target and filled in units, decision and arrival prices, average_fill, final_mark at the evaluation cutoff and total explicit fees in cash. Set average_fill to zero for no fills.

Required fields are `side`, `target`, `decision`, `arrival`, `filled`, `average_fill`, `final_mark`, `fees`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Measure delay and execution costs on filled units. Mark the unfilled balance from decision to final mark. Invert all price differences for a sell and add fees once. Divide the result by target decision notional for basis points.

## Interpret the result

Reconcile the four components to the total and call out whether the unfilled balance helped or hurt. State when the decision and cutoff occurred.

A different cutoff can reverse the apparent opportunity cost. The calculation treats the full target as executable on paper at the decision price.

If validation fails, surface the specific issue. Never replace missing observations with example values.
