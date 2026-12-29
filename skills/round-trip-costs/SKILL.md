---
name: round-trip-costs
description: "Solve the break-even exit for a cash long after per-side commissions and fixed ticket charges. Use to reconcile a closed position to its actual net return."
---

# Round-Trip Break-Even Price

## Prepare the inputs

Use positive entry and exit prices, quantity, decimal numbers of basis points for buy_bps and sell_bps, and one fixed_each cash charge per ticket. Both commissions are paid in quote currency.

Required fields are `entry`, `exit`, `quantity`, `buy_bps`, `sell_bps`, `fixed_each`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Apply the entry fee to purchase value and the exit fee to sale value. For break-even, divide the purchase plus both fixed charges and entry commission by units times one minus the exit rate.

## Interpret the result

Show gross and net cash P&L, total fees, break-even price and net return on initial cash including purchase costs.

Enter executed prices if spreads and slippage are already embedded. The model assumes one buy and one sale with no partial-ticket surcharges.

If validation fails, surface the specific issue. Never replace missing observations with example values.
