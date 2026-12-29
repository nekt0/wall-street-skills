---
name: crypto-token-valuation
description: "Compare circulating market value with fully diluted valuation and alternative float scenarios. Use to separate implied price changes from supply expansion."
---

# Token Float and Dilution Scenarios

## Prepare the inputs

Use price in one reporting currency, circulating units and finite max_supply at the valuation date. Pair each future_float scenario with value_growth as a decimal change in circulating market cap relative to today.

Required fields are `price`, `circulating`, `max_supply`, `future_float`, `value_growth`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Value current and maximum supplies at today's price. Divide each scenario's assumed aggregate value by its new float. Separately solve how much aggregate value must grow to keep the current price unchanged.

## Interpret the result

Show circulating value, fully diluted value, current float share and the implied unit price in each independent scenario. Contrast assumed value growth with price-neutral growth.

FDV is a static multiplication. These scenarios do not model selling pressure or predict price. Avoid the maximum-supply convention for uncapped issuance.

If validation fails, surface the specific issue. Never replace missing observations with example values.
