---
name: execution-vwap
description: "Compare a buy or sell program with market VWAP over the same window. Use for post-trade execution review when both prints and fills are available."
---

# Execution vs Market VWAP

## Prepare the inputs

Provide side as buy or sell. Pair market_prices with market_sizes and fill_prices with fill_sizes. Use positive prices and quantities for one instrument and a common session window. Enter total fees in quote currency.

Required fields are `side`, `market_prices`, `market_sizes`, `fill_prices`, `fill_sizes`, `fees`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Weight each set of prints by size. Multiply the difference between execution and market VWAP by filled size and direction. Add fees, then normalize by filled size valued at market VWAP.

## Interpret the result

Show both benchmarks and reconcile the gross signed cost to the fee-inclusive cost. Positive values are unfavorable for either side. Identify the exact window and excluded trades.

An incomplete tape or a different auction policy changes the benchmark. The result cannot isolate market impact from timing.

If validation fails, surface the specific issue. Never replace missing observations with example values.
