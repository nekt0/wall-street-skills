---
name: lbo-returns
description: "Model a sponsor equity investment, annual debt paydown and exit proceeds. Use to separate EBITDA growth, exit multiple changes and debt reduction in a simplified LBO."
---

# Leveraged Buyout Returns

## Prepare the inputs

Enter positive entry EBITDA and purchase multiple, opening debt and transaction fees. Supply one nonnegative annual_cash amount per year available after interest, tax, reinvestment and working capital but before principal. Enter nonnegative exit EBITDA and exit multiple.

Required fields are `entry_ebitda`, `entry_multiple`, `debt`, `fees`, `annual_cash`, `exit_ebitda`, `exit_multiple`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Start from debt-free, cash-free entry EV plus fees less acquisition debt. Sweep available cash to outstanding principal and retain excess cash. Deduct ending debt from exit EV and add retained cash. Floor equity proceeds at zero. Annualize MOIC over the holding years.

## Interpret the result

Show opening sponsor capital, debt schedule, cash retained, exit proceeds and annualized return. Reconcile raw exit equity change to EBITDA growth at the entry multiple, repricing, cash generation and entry fees.

No interim dividends, sponsor follow-on contributions, defaults or exit costs. Cash forecasts must already reflect changing interest and taxes. A negative raw equity value flags uncovered debt.

If validation fails, surface the specific issue. Never replace missing observations with example values.
