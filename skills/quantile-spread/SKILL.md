---
name: quantile-spread
description: "Compare equal-weight forward returns for assets with the highest and lowest signal scores on one formation date."
---

# Cross-sectional tail spread

## Prepare the inputs

Align one `scores` vector with decimal `forward_returns` for the same assets over the same subsequent horizon. Choose `tail_size` as the number of assets per leg. Supply at least two disjoint legs and no ties across their boundaries.

Required fields are `scores`, `forward_returns`, `tail_size`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Sort observations by score, take equal counts from both ends and subtract the low mean from the high mean. Refuse a boundary tie rather than choose constituents using their input order.

## Interpret the result

Give the zero-based constituents, gross leg returns and high-minus-low spread per unit of long notional. A half-sized position on each side halves this spread on gross exposure.

A single cross-section can reflect sector bets. A realizable strategy also needs borrow availability, trading costs and unbiased membership records.

If validation fails, surface the specific issue. Never replace missing observations with example values.
