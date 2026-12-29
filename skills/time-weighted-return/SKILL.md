---
name: time-weighted-return
description: "Separate investment performance from deposits and withdrawals using subperiod valuations and end-of-period external cash flows."
---

# Time-weighted performance

## Prepare the inputs

Supply initial invested value, chronological ending_values after each external flow, and aligned end_flows. Deposits are positive, withdrawals negative. Split the series at every external cash flow.

Required fields are `initial`, `ending_values`, `end_flows`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Remove each end flow from that period's final value before computing its return. Link gross returns geometrically and reconcile net dollar gain.

## Interpret the result

Compare linked return with currency gain and net external flows. If their signs differ, discuss the size and timing of deposits.

Mid-period transfers require fresh valuations. Dividends retained inside the account are investment performance, not external deposits.

If validation fails, surface the specific issue. Never replace missing observations with example values.
