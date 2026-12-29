---
name: rebalance-plan
description: "Translate current holding values and an external cash flow into the purchases or sales needed to reach a target mix."
---

# Cash-aware rebalancing

## Prepare the inputs

Provide market values and decimal target weights in matching asset order. Use one currency. Positive cash_flow means an external deposit and negative means a withdrawal.

Required fields are `values`, `target`, `cash_flow`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Calculate post-flow wealth and multiply it by each target. Subtract the current position from each desired market value. Targets must be nonnegative and sum to one.

## Interpret the result

Label trades by the original asset order. Positive trade values denote purchases. Verify purchases minus sales equals the external cash flow, allowing for floating-point noise.

The amounts assume divisible units with no fees, taxes or restricted holdings. They are hypothetical differences, not submitted orders.

If validation fails, surface the specific issue. Never replace missing observations with example values.
