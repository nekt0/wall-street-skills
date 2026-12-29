---
name: cash-flow-reconciliation
description: "Trace opening cash to the reported closing balance across operating, investing, financing and translation movements. Use to isolate unmatched cash changes."
---

# Cash Flow Reconciliation

## Prepare the inputs

Enter nonnegative opening and closing cash balances on the same basis. Supply signed operating, investing, financing, fx and other changes for that interval. Outflows are negative. Use a nonnegative absolute tolerance in the reporting units.

Required fields are `opening`, `operating`, `investing`, `financing`, `fx`, `other`, `closing`, `tolerance`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Sum the five movements once. Compare the implied close with the reported close and show the intermediate balance after operating and investing flows.

## Interpret the result

Explain whether financing added or absorbed cash. A positive unexplained change means reported closing cash exceeds the modeled balance. Trace a material gap to the notes.

Reconcile restricted cash, equivalents and overdrafts consistently. Avoid counting the exchange movement twice.

If validation fails, surface the specific issue. Never replace missing observations with example values.
