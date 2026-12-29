---
name: merger-accretion
description: "Model the full-year earnings per share effect of a debt and stock financed acquisition. Use to solve for pretax synergies required for EPS neutrality."
---

# Merger EPS Accretion

## Prepare the inputs

Enter annual after-tax buyer_income and target_income, positive buyer_shares, issue_price and equity purchase_price. Set the debt_fraction of price, annual debt_rate and tax_rate as decimals. Enter annual pretax signed synergies and incremental amortization. Match currency and share scales.

Required fields are `buyer_income`, `buyer_shares`, `issue_price`, `target_income`, `purchase_price`, `debt_fraction`, `debt_rate`, `synergies`, `amortization`, `tax_rate`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Fund the nondebt portion with newly issued shares. Adjust combined earnings by after-tax synergies less after-tax financing and amortization costs. Solve for the pretax synergy at which pro forma EPS equals standalone EPS.

## Interpret the result

Compare standalone and pro forma EPS. Show dilution or accretion as a rate when buyer earnings are positive, otherwise report the absolute EPS change. Negative neutral synergies indicate room for a cost overrun.

Assumes a full year of ownership and tax deductibility for incremental expenses. Excludes closing costs, integration charges and refinancing of target debt. EPS accretion alone cannot establish value creation.

If validation fails, surface the specific issue. Never replace missing observations with example values.
