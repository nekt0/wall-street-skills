---
name: dcf-valuation
description: "Value an operating business from annual unlevered cash flows using a terminal growth model. Use to test how WACC and net debt affect an implied per-share value."
---

# Discounted Cash Flow Valuation

## Prepare the inputs

Supply annual end-of-year free cash flows to the firm (fcff) starting one year from valuation. Use a positive normalized final cash flow. Enter annual wacc and terminal_growth as decimals, signed net_debt and positive diluted shares. Match currency and share scales.

Required fields are `fcff`, `wacc`, `terminal_growth`, `net_debt`, `shares`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Discount each annual FCFF at WACC. Value the terminal business at year N as FCFF in year N times one plus growth divided by the WACC less growth spread. Discount that value N years. Deduct net debt once. Repeat at WACC plus and minus 100 basis points when valid.

## Interpret the result

Separate the explicit and terminal present values. Show terminal weight for positive enterprise value and the per-share sensitivity. Null lower-WACC sensitivity means the growth condition failed. A negative equity residual indicates a funding gap in the model.

Use the same currency and inflation basis throughout. The perpetuity requires sustainable margins and reinvestment. This simplified bridge assumes no other nonoperating assets or senior claims.

If validation fails, surface the specific issue. Never replace missing observations with example values.
