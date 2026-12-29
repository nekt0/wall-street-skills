---
name: roic-spread
description: "Reconcile operating income to after-tax return on invested capital and the capital charge. Use to measure the spread over a specified cost of capital."
---

# ROIC and Economic Profit

## Prepare the inputs

Enter annual operating profit before interest and tax (ebit), decimal tax_rate and annual wacc. Use the opening and closing operating invested_capital after excluding nonoperating items.

Required fields are `ebit`, `tax_rate`, `invested_capital`, `wacc`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Apply the supplied tax rate to signed EBIT. Divide resulting NOPAT by average invested capital. Subtract the capital charge, average capital times WACC, to obtain economic profit.

## Interpret the result

Report ROIC and WACC as rates, their gap in percentage points and economic profit in the original currency. Verify the gap times average capital equals economic profit.

The model assumes losses receive an immediate tax benefit. Match lease, acquisition and research capitalization policies before comparing companies.

If validation fails, surface the specific issue. Never replace missing observations with example values.
