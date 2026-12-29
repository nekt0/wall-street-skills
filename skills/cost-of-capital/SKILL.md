---
name: cost-of-capital
description: "Estimate the weighted average cost of capital from market financing weights, CAPM equity cost and an after-tax borrowing rate. Use to document assumptions behind an FCFF discount rate."
---

# Weighted Cost of Capital

## Prepare the inputs

Enter positive market_equity and nonnegative market_debt in identical currency units. Use annual decimal risk_free, equity_premium, current pretax borrowing_rate and marginal tax_rate. Supply an equity beta reflecting the target financing mix.

Required fields are `market_equity`, `market_debt`, `risk_free`, `beta`, `equity_premium`, `borrowing_rate`, `tax_rate`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Compute CAPM equity cost as risk-free rate plus beta times the equity premium. Multiply borrowing cost by one less the tax rate. Combine both costs using the supplied market weights.

## Interpret the result

Show the two weights and their separate contributions to WACC. Report the modeled tax shield in percentage points. Flag an unusual sign or financing mix before using the rate.

Assumes deductible interest and a stable market-value capital structure with only debt and common equity. Historical coupons can be a poor proxy for a current borrowing rate.

If validation fails, surface the specific issue. Never replace missing observations with example values.
