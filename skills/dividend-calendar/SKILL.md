---
name: dividend-calendar
description: "Group scheduled dividends by payment month. Estimate gross income, withholding and net cash from per-event eligible shares."
---

# Dividend cash calendar

## Prepare the inputs

Use aligned arrays of ISO payment dates, eligible shares, dividend per share and assumed withholding fractions for each event. Convert to one currency first.

Required fields are `pay_dates`, `shares`, `per_share`, `withholding`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Multiply the entitled share balance by each payment, apply the supplied withholding fraction, and accumulate by calendar payment month.

## Interpret the result

Show monthly net receipts alongside gross and withheld totals. Distinguish a supplied payment schedule from an extrapolated dividend yield.

Confirm entitlement separately against record and ex-dividend dates. Withholding is a supplied scenario, not a determination of tax liability.

If validation fails, surface the specific issue. Never replace missing observations with example values.
