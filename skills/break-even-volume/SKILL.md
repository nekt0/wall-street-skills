---
name: break-even-volume
description: "Model unit contribution, break-even volume, safety margin and units needed to hit an operating profit target. Use for single-product cost-volume planning."
---

# Break-Even and Target Volume

## Prepare the inputs

Supply sales price and unsigned variable_cost per unit, period fixed_cost, whole planned units and a nonnegative target_profit for the same period. Keep all amounts in one currency.

Required fields are `price`, `variable_cost`, `fixed_cost`, `units`, `target_profit`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Divide fixed costs, then fixed costs plus target profit, by the unit contribution. Round required sales upward to whole units. Compute the safety margin against the exact fractional break-even volume.

## Interpret the result

Give the two required volumes and the planned profit cushion. A negative safety margin signals a shortfall. When planned volume is zero the relative margin is null.

A single-product linear cost model ignores volume discounts, capacity changes, product mix and inventory movements.

If validation fails, surface the specific issue. Never replace missing observations with example values.
