---
name: spread-audit
description: "Audit fill quality against prevailing quotes for a single order side. Use when each execution has a synchronized bid and ask."
---

# Quoted and Effective Spread Audit

## Prepare the inputs

Pair bid, ask, fills and sizes row by row for one instrument. Each row uses the quote at order receipt, the actual fill price and its quantity. Set side to buy or sell.

Required fields are `side`, `bid`, `ask`, `fills`, `sizes`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Compare the quoted width with twice the signed distance from the midpoint. Weight both by executed units. Price improvement sums the cash saved against the ask on buys or the bid on sells.

## Interpret the result

State both weighted spreads per unit, total improvement and the count of fills outside the quote. Check the sign on trades executed through the midpoint.

Locked quotes have zero quoted width. Clock skew, quote changes and hidden liquidity can make the outside count misleading.

If validation fails, surface the specific issue. Never replace missing observations with example values.
