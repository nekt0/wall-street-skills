---
name: factor-neutralization
description: "Remove industry or sector means from cross-sectional scores and identify groups where neutralization eliminates every signal."
---

# Sector-neutral signals

## Prepare the inputs

Align `scores` and nonempty string `groups` for at least two assets on one date. Labels are case-sensitive after trimming whitespace and must reflect classifications available at the time.

Required fields are `scores`, `groups`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Subtract the equally weighted mean score of each group from its members. Preserve original asset order and identify groups whose residual scores are all zero.

## Interpret the result

Give residual scores, group means and singleton count. Verify that each group’s residuals sum to approximately zero. A one-member group necessarily loses all variation.

Demeaning removes only the specified group averages. Subsequent rank transformations, caps and unequal weights can restore group exposures.

If validation fails, surface the specific issue. Never replace missing observations with example values.
