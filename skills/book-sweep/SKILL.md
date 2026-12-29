---
name: book-sweep
description: "Replay how a hypothetical marketable limit order consumes displayed depth. Use to inspect partial fills, average price and book impact against the best level."
---

# Order Book Sweep

## Prepare the inputs

Provide positive quantity and limit. For side buy, use increasing ask prices and corresponding sizes. For sell, use decreasing bids. Supply a single snapshot and aggregate duplicate levels first.

Required fields are `side`, `prices`, `sizes`, `quantity`, `limit`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Consume eligible prices from the best level up to the limit or target. Compare actual cash value on the filled quantity with a hypothetical full fill of those same units at the first quote.

## Interpret the result

Give the level-by-level fill sizes, average, unfilled units and extra cash cost versus the first quote. A null price means no executable level.

This static replay excludes fees, queue changes, hidden size and cancellation latency. Unfilled units remain unvalued.

If validation fails, surface the specific issue. Never replace missing observations with example values.
