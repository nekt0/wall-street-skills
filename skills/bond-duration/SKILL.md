---
name: bond-duration
description: "Price a fixed-rate bullet bond on a coupon date and estimate interest rate risk using Macaulay duration, modified duration, DV01 and exact shock repricing."
---

# Bond duration and repricing

## Prepare the inputs

Use positive face value, nonnegative annual coupon and annual nominal yield as decimals. Set payments_per_year to the compounding frequency, periods to remaining payments and shock_bps to a signed parallel shift.

Required fields are `face`, `coupon`, `annual_yield`, `payments_per_year`, `periods`, `shock_bps`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Discount each coupon and principal payment at nominal yield divided by frequency. Weight years to payment by present value. Reprice all flows at the shocked yield.

## Interpret the result

Report currency price per face amount, both durations in years, the positive DV01 magnitude and the exact versus linear price changes.

This assumes settlement immediately after a coupon and fixed cash flows. Callable, defaultable and irregular bonds need different models.

If validation fails, surface the specific issue. Never replace missing observations with example values.
