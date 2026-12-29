---
name: option-greeks
description: "Value a European call or put and measure spot, volatility, time and rate sensitivities under the Black–Scholes–Merton model with continuous yield."
---

# European option Greeks

## Prepare the inputs

Set kind to call or put. Supply positive spot, strike, years to expiry and annual volatility. Rate and dividend_yield are continuously compounded annual rates. Use decimals, so 20% volatility is 0.20.

Required fields are `kind`, `spot`, `strike`, `years`, `volatility`, `rate`, `dividend_yield`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Use the standard normal CDF at d1 and d2. Discount spot by the dividend yield and strike by the risk-free rate. Differentiate the model price per underlying unit.

## Interpret the result

Quote theoretical price, delta, gamma and theta per calendar day. Vega and rho use a one percentage point move. State that no contract multiplier is included.

These are local model sensitivities with flat volatility and rates. They omit early exercise and discrete dividends.

If validation fails, surface the specific issue. Never replace missing observations with example values.
