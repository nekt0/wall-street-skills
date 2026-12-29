---
name: position-sizing
description: "Model a proposed long or short trade against a cash risk budget, a stop, round-trip costs and a gross exposure cap. Use for scenario sizing in whole lots."
---

# Position sizing under a loss budget

## Prepare the inputs

Set `side` to long or short. Give positive `entry`, `stop`, `max_notional` and `risk_cash` in one currency. Enter estimated round-trip friction as `cost_per_unit` and whole units per `lot`.

Required fields are `side`, `entry`, `stop`, `risk_cash`, `max_notional`, `cost_per_unit`, `lot`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Take the smaller of gross exposure capacity and loss capacity. Divide by the lot size and round down. The modeled loss assumes a fill at the stop.

## Interpret the result

Show the binding limit, whole units, notional, modeled loss and unused cash risk. If zero lots fit, report that explicitly.

A gap through the stop, a short squeeze or an unavailable fill can make the actual loss larger.

If validation fails, surface the specific issue. Never replace missing observations with example values.
