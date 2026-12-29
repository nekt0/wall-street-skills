---
name: enterprise-equity-bridge
description: "Reconcile consolidated enterprise value to common equity and diluted value per share. Use to quantify debt, preferred claims, minority interests and excess cash adjustments."
---

# Enterprise to Equity Bridge

## Prepare the inputs

Use a consolidated operating enterprise_value, gross debt, preferred stock, minority interest, excess_cash and other nonoperating_assets. Enter each adjustment as a nonnegative magnitude. Use matching monetary and diluted_shares scales.

Required fields are `enterprise_value`, `debt`, `preferred`, `minority`, `excess_cash`, `nonoperating_assets`, `diluted_shares`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Deduct gross debt, preferred equity and minority claims. Add excess cash and other investments excluded from operating value. Divide the resulting common equity residual by the diluted share count.

## Interpret the result

Show gross claims, cash offsets, net debt and the signed bridge. A negative residual indicates claims exceed modeled assets. Verify that operations and minority claims cover the same subsidiaries.

Avoid counting cash twice or deducting convertibles already treated as equity in diluted shares. Add lease liabilities to debt only on a consistent valuation basis.

If validation fails, surface the specific issue. Never replace missing observations with example values.
