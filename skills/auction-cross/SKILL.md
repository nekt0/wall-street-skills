---
name: auction-cross
description: "Reconstruct a simplified single-price call auction from bid and offer ladders. Use to explain matched size, imbalance and ties at the clearing price."
---

# Call Auction Clearing Price

## Prepare the inputs

List distinct positive prices from low to high. Supply nonnegative bids and asks as quantities at each limit, including zero for an empty side, plus a positive reference price. Use whole units.

Required fields are `prices`, `bids`, `asks`, `reference`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

For each submitted price sum demand at or above it and supply at or below it. Maximize matched units, then minimize absolute imbalance and distance from reference. Resolve an exact tie at the lower price.

## Interpret the result

Display candidate sizes in input order, the selected price and excess demand. Positive imbalance means more buys than sells. No crossing interest returns a null price.

These are illustrative tie rules. Live exchanges may include market interest, collars, hidden orders and different candidate prices.

If validation fails, surface the specific issue. Never replace missing observations with example values.
