---
name: volatility-target
description: "Replay a capped inverse-volatility exposure rule using previously available forecasts and subsequent realized returns."
---

# Volatility targeting replay

## Prepare the inputs

Align each positive `forecast_vol` with the `forward_returns` observation realized after that prediction. Use chronological decimal simple returns and match the `target` volatility horizon to the forecasts. Set `cap` as a positive exposure multiple.

Required fields are `forecast_vol`, `forward_returns`, `target`, `cap`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Scale each return by the smaller of the cap or target divided by estimated volatility. Compound scaled and unscaled paths separately. Reject a scaled path that wipes out equity because subsequent rebalancing would be undefined.

## Interpret the result

Show the two compound returns, exposure path and number of binding caps. Ask when each forecast became available and check the result against the unscaled series.

This idealized replay assumes zero borrowing costs, cash yield and rebalancing friction. Forecast error can leave realized risk well above target.

If validation fails, surface the specific issue. Never replace missing observations with example values.
