---
name: sec-facts
description: "Extract the latest disclosed value of an exact XBRL period and unit from a saved SEC Company Facts JSON as of a filing date. Use to check restatements or avoid future data."
---

# Point-in-time SEC facts

## Prepare the inputs

Pass a saved SEC companyfacts response as company, exact taxonomy, tag and unit strings, and ISO end and as_of dates. Use an ISO start date for duration facts or JSON null for instant facts.

Required fields are `company`, `taxonomy`, `tag`, `unit`, `start`, `end`, `as_of`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Select only matching start and end dates. Exclude filings dated after as_of. Use the latest eligible filing day and reject conflicting values on that day. Return the accession, filing form and original unit when available.

## Interpret the result

Cite the tag, unit, reporting period, filing date and accession. Report any change since the first available filing as a revision to the observation. Keep raw dollars distinct from millions in printed reports.

Filing dates lack intraday availability. A later observation can be a comparative figure. Inspect the filing before attributing a change to an accounting restatement.

If validation fails, surface the specific issue. Never replace missing observations with example values.
