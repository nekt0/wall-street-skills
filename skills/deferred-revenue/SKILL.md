---
name: deferred-revenue
description: "Roll a prepaid contract liability through new deferrals and recognized revenue. Use to flag impossible releases and reconcile an ending deferred revenue balance."
---

# Deferred Revenue Schedule

## Prepare the inputs

Enter nonnegative opening and reported_close contract liabilities. Supply chronological new deferrals, unsigned amounts released to revenue, and signed other movements such as FX, in identical units.

Required fields are `opening`, `deferrals`, `released`, `other`, `reported_close`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Add new deferrals and other movements, then deduct releases in each period. Reject a negative closing liability. Reconcile the last modeled balance to the reported close.

## Interpret the result

Show balances and the share of movements attributable to deferrals versus releases. Report the final signed mismatch. Distinguish released balances from total revenue.

Use a consistent contract pool. This mechanical bridge cannot decide when an obligation was fulfilled or estimate all customer billings.

If validation fails, surface the specific issue. Never replace missing observations with example values.
