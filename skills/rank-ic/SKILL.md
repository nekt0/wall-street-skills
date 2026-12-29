---
name: rank-ic
description: "Measure how well one cross-sectional factor ranking agrees with forward returns using Spearman correlation with average tie ranks."
---

# Rank information coefficient

## Prepare the inputs

Provide aligned `scores` and decimal `forward_returns` for at least three assets at one formation date. Keep the ranking direction fixed and use a common subsequent holding horizon.

Required fields are `scores`, `forward_returns`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Assign average one-based ranks to ties and correlate the two rank vectors. Tie counts are the number of observations beyond the first at each repeated value.

## Interpret the result

Show the rank IC, number of assets and tie counts. A positive value means higher scores tended to align with higher outcomes. Inspect the underlying ranks when ties are frequent.

One date gives no time-series evidence of persistence. A monotone ranking can still yield a negative return after turnover and costs.

If validation fails, surface the specific issue. Never replace missing observations with example values.
