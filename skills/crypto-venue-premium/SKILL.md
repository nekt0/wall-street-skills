---
name: crypto-venue-premium
description: "Normalize historical token prices from two quote currencies and reconcile the displayed premium to net proceeds. Use for a retrospective transfer-cost audit."
---

# Cross-Venue Premium Audit

## Prepare the inputs

Provide base token quantity, entry_ask and exit_bid in venue quote units, and entry_fx and exit_fx as reporting currency per quote unit. Set entry_bps and exit_bps as fee basis points, withdraw_units in base tokens and fixed cash_cost in reporting currency.

Required fields are `quantity`, `entry_ask`, `exit_bid`, `entry_fx`, `exit_fx`, `entry_bps`, `exit_bps`, `withdraw_units`, `cash_cost`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Convert each side to reporting currency. Charge the entry commission on purchased units and the exit commission on the smaller quantity actually delivered. Solve the exit quote that covers total outlay.

## Interpret the result

Compare the normalized headline premium with the fee-adjusted cash difference, delivered quantity and break-even exit bid in the second venue's native quote currency.

Assumes the supplied prices hold for the full size. Transfer delays, deposit restrictions, thin depth and changing FX can erase an apparent premium.

If validation fails, surface the specific issue. Never replace missing observations with example values.
