---
name: point-in-time-join
description: "Attach only previously released data to decision times and flag stale or unavailable values before running a backtest."
---

# Point-in-time data alignment

## Prepare the inputs

Use numeric `release_times` for actual public availability, aligned `values`, and numeric `decision_times`. Both time vectors must be strictly increasing in the same units. Set positive `max_age` in those units. Prefer integer Unix seconds in UTC.

Required fields are `release_times`, `values`, `decision_times`, `max_age`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

For each decision, select the most recent release strictly earlier than that decision. Drop a match if its age exceeds the limit. Return null and a reason for every gap.

## Interpret the result

Show usable matches, stale releases and missing-history counts. Check that the source times for usable rows precede the decisions. A simultaneous announcement is deliberately excluded.

This operates on one ordered stream. Use original vintages and model publication delays. Sorting a revised data dump by period end cannot reconstruct what was public.

If validation fails, surface the specific issue. Never replace missing observations with example values.
