---
name: retained-earnings
description: "Tie the retained earnings movement to period profit, declared dividends and other equity adjustments. Use to find a missing distribution or restatement."
---

# Retained Earnings Roll-Forward

## Prepare the inputs

Use signed opening and closing retained earnings balances, earnings attributable to that equity account, nonnegative dividends declared and signed adjustments such as restatements or transfers. Use one reporting perimeter and currency scale.

Required fields are `opening`, `earnings`, `dividends`, `adjustments`, `closing`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Add earnings and other adjustments to the opening balance, then subtract dividends. Solve the same equation backwards for the dividend amount implied by the reported closing balance.

## Interpret the result

Compare reported dividends with implied dividends. Give the unexplained closing difference and show payout only for positive earnings.

Declared dividends can differ from cash paid. A residual may reflect a missing transfer or a restated opening balance, rather than a distribution.

If validation fails, surface the specific issue. Never replace missing observations with example values.
