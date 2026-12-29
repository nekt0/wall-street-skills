---
name: margin-cushion
description: "Measure a long margin account's equity, maintenance excess, modeled call threshold and funding deficit after a price shock."
---

# Margin account cushion

## Prepare the inputs

Provide positive shares and price for one long holding, fixed nonnegative loan, maintenance fraction in [0, 1), and a signed decimal price shock of at least −1.

Required fields are `shares`, `price`, `loan`, `maintenance`, `shock`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Equity equals market value less the fixed debit. Excess subtracts required equity from equity. Solve for the price at which excess reaches zero.

## Interpret the result

Compare present excess with post-shock excess, call price per share and cash needed to eliminate any modeled deficit. Use the supplied house rate.

This simplified one-asset maintenance calculation ignores interest, other collateral and changing broker terms.

If validation fails, surface the specific issue. Never replace missing observations with example values.
