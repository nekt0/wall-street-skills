---
name: estimate-revisions
description: "Measure revision breadth and forecast dispersion in a matched analyst panel for one company, metric and horizon."
---

# Analyst estimate revisions

## Prepare the inputs

Pass before and after arrays with the same analysts in matching order. Hold the fiscal period, currency, split adjustment and accounting basis fixed.

Required fields are `before`, `after`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Compute the change for each matched analyst. Net breadth is upgrades minus downgrades divided by the entire matched sample, including unchanged estimates.

## Interpret the result

Show analyst count, up, down, flat, mean and median change, and the shift in sample dispersion. Flag cases where a few large changes dominate.

This matched-panel statistic omits entrants and exits. It may differ from a provider's published consensus.

If validation fails, surface the specific issue. Never replace missing observations with example values.
