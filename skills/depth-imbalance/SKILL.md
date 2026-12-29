---
name: depth-imbalance
description: "Compare top-of-book pressure with cumulative depth across price levels. Use to explain when the size-weighted midpoint differs from the quoted midpoint."
---

# Order Book Depth Imbalance

## Prepare the inputs

Use a simultaneous snapshot. Provide bid_prices in decreasing and ask_prices in increasing order with matching bid_sizes and ask_sizes. Use the same number of positive, nonempty levels on each side.

Required fields are `bid_prices`, `bid_sizes`, `ask_prices`, `ask_sizes`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Divide cumulative bid size minus cumulative ask size by total size at each depth. Weight the best ask by the best bid quantity and the best bid by the best ask quantity.

## Interpret the result

Show midpoint, weighted midpoint and spread. Compare imbalance at depth one with the final level and flag any sign reversal.

Displayed depth can vanish. Equal numbers of price levels can cover very different distances from the midpoint.

If validation fails, surface the specific issue. Never replace missing observations with example values.
