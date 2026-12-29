---
name: operating-profit-bridge
description: "Explain an operating profit change through sales, gross margin and operating expense effects. Use to trace margin compression or operating leverage."
---

# Operating Profit Bridge

## Prepare the inputs

Pass sales, cogs and opex as equal-period pairs ordered prior then current, in one currency scale. Use positive sales and unsigned expenses. Keep cost of sales outside opex.

Required fields are `sales`, `cogs`, `opex`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Apply the old gross margin to the sales change. Value the gross margin change on current sales. Subtract incremental operating expenses. This assigns the interaction to the margin effect.

## Interpret the result

Walk from prior operating profit to the current figure. Label each signed contribution and show the gross margin movement in basis points. Reconcile their sum to the total change.

The sales effect includes price and mix. Without unit data it cannot be attributed solely to volume.

If validation fails, surface the specific issue. Never replace missing observations with example values.
