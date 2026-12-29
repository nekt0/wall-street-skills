---
name: crypto-futures-basis
description: "Compare the basis and annualized carry implied by dated crypto futures. Use to separate near-expiry premium from the calendar curve."
---

# Crypto Futures Term Structure

## Prepare the inputs

Use one spot quote and contemporaneous futures prices per coin. Enter days to expiry as increasing positive whole days. annual_carry is a decimal simple financing and storage assumption on a 365-day basis.

Required fields are `spot`, `days`, `futures`, `annual_carry`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Subtract spot from each future, divide by spot for relative basis and scale by 365 over days for a simple annualization. Subtract annual carry and compare adjacent contracts in quote currency.

## Interpret the result

Pair every price premium or discount with its tenor. Show implied carry after the financing assumption. Flag near-expiry sensitivity and any inverted adjacent spreads.

Indicative premiums omit execution, settlement index differences, collateral needs and liquidation risks. Exclude perpetual contracts.

If validation fails, surface the specific issue. Never replace missing observations with example values.
