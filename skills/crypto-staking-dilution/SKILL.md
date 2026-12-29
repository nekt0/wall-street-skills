---
name: crypto-staking-dilution
description: "Reconcile compounded staking rewards to ownership-share changes. Use when token count grows while the network supply and validator charges also change."
---

# Staking Rewards vs Supply Growth

## Prepare the inputs

Use positive starting_units, per-period gross_rates on opening tokens, decimal supply_growth over the same periods, and absolute unit_losses at period end. Commission is a decimal share of gross rewards.

Required fields are `starting_units`, `gross_rates`, `supply_growth`, `commission`, `unit_losses`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Deduct commission from each reward and immediately restake the remainder after losses. Chain supply growth separately. Divide personal token growth by total supply growth to measure relative ownership change.

## Interpret the result

Reconcile opening units plus rewards after commission less unit losses to the ending balance. Compare net unit return and the change in ownership share.

These are token units, not fiat gains. Supply definitions must match across periods. The model excludes delayed rewards, discretionary transfers and price changes.

If validation fails, surface the specific issue. Never replace missing observations with example values.
