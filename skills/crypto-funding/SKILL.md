---
name: crypto-funding
description: "Reconstruct funding transfers for a linear perpetual position across settlements. Use to reconcile changes in exposure, funding sign and trading P&L."
---

# Perpetual Funding Ledger

## Prepare the inputs

Align signed_units in base tokens, positive contract marks and decimal rates at actual funding assessments. Long quantities are positive. Pass trading P&L excluding funding and total trading fees in quote currency.

Required fields are `signed_units`, `marks`, `rates`, `trade_pnl`, `fees`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

At each assessment negate signed units times mark times funding rate. Sum credits and debits separately. Add the net transfer to trade_pnl and subtract nonnegative fees once.

## Interpret the result

Show the signed payment schedule, paid and received totals, net funding and fee-adjusted P&L. Positive funding_cash is income to the account.

Use realized interval rates for a discrete linear contract. Annualized rates, continuously accrued funding and inverse contracts require different inputs or treatment.

If validation fails, surface the specific issue. Never replace missing observations with example values.
