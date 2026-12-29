---
name: volume-schedule
description: "Construct an integer-lot paper execution schedule from forecast volume buckets. Use to audit rounding, timing and participation before simulating costs."
---

# Volume-Weighted Lot Schedule

## Prepare the inputs

Enter quantity and lot_size as positive integers in the same units. Use nonnegative forecast volumes in chronological buckets. Quantity must be divisible by lot_size.

Required fields are `quantity`, `lot_size`, `volumes`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Allocate whole lots in proportion to forecast volume by flooring each quota. Assign remaining lots to the largest fractional remainders, resolving ties by earlier bucket.

## Interpret the result

Verify that cumulative size ends at quantity. Compare peak and average participation. Flag buckets that exceed projected volume. Zero-volume buckets have null participation.

Forecast volumes may diverge from realized liquidity. This baseline schedule has no live routing, venue constraints or hard participation cap.

If validation fails, surface the specific issue. Never replace missing observations with example values.
