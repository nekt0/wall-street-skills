---
name: ownership-changes
description: "Compare two normalized 13F-style snapshots from one manager. Separate new, exited, increased and reduced reported positions by security ID."
---

# Institutional holdings changes

## Prepare the inputs

Pass prior and current objects keyed by consistent security identifiers with strictly positive share counts. Consolidate duplicates first. Include only comparable share positions for the same manager and account scope.

Required fields are `prior`, `current`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Compare the union of identifiers, treating an absent reported position as zero for this comparison. Separate entries, exits and changes in surviving positions. Preserve the numeric share delta per ID.

## Interpret the result

Show the most important changes with both reporting dates and filing dates when supplied. Say that a position disappeared from the reported set rather than assuming a sale.

Reporting lags, thresholds, confidential treatment, stock splits and identifier changes can distort differences. Disclosures are incomplete snapshots.

If validation fails, surface the specific issue. Never replace missing observations with example values.
