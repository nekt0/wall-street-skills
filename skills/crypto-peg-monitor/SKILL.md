---
name: crypto-peg-monitor
description: "Measure time outside a peg tolerance, the longest excursion and extreme deviations. Use with observed stablecoin prices and actual durations between updates."
---

# Stablecoin Peg Excursions

## Prepare the inputs

Give a positive target in quote units, chronological positive prices, and minutes for which each price was observed, including the final interval. Enter tolerance_bps as a nonnegative threshold.

Required fields are `target`, `prices`, `minutes`, `tolerance_bps`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Compute deviations relative to target in basis points. Count intervals strictly outside the symmetric band and join adjacent out-of-band intervals regardless of side. Weight absolute deviations by duration.

## Interpret the result

Report time below and above, longest uninterrupted excursion, most extreme price and time-weighted absolute deviation. Identify whether the last interval remains outside.

A point quote is carried throughout its supplied interval. Exclude feed gaps or explicitly state the stale-price assumption. A single venue cannot establish redemption value.

If validation fails, surface the specific issue. Never replace missing observations with example values.
