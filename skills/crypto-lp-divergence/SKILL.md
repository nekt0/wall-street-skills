---
name: crypto-lp-divergence
description: "Estimate divergence loss relative to holding both assets in a full-range 50/50 liquidity pool. Use to calculate the fee income needed to offset rebalancing."
---

# Liquidity Provider vs Holding

## Prepare the inputs

Supply positive base_units deposited and initial_price and final_price in the quote asset. Match the initial base value with equal quote value. Enter fees_earned and costs as nonnegative terminal quote amounts.

Required fields are `base_units`, `initial_price`, `final_price`, `fees_earned`, `costs`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Keep the product of initial reserves fixed while moving their ratio to the final relative price. Value the new reserves and the unchanged original tokens in quote units. Overlay separate fee income and costs.

## Interpret the result

State ending token balances, pre-fee divergence versus holding, net value difference and fee income required to compensate. Distinguish relative underperformance from an absolute cash loss.

Assumes full-range equilibrium, a stable quote unit for reporting and externally accounted fees. Reinvested fees, concentrated ranges and changing liquidity alter the outcome.

If validation fails, surface the specific issue. Never replace missing observations with example values.
