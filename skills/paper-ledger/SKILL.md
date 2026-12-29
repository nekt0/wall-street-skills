---
name: paper-ledger
description: "Rebuild a long-only cash account from chronological whole-share fills. Use to reconcile cash, inventory and realized versus unrealized P&L under moving-average cost."
---

# Paper Trading Ledger

## Prepare the inputs

Set starting_cash with no opening inventory, a final positive mark, and chronological units, prices and fees. Units are signed whole shares, buys positive. Use one asset and nonnegative cash charges.

Required fields are `starting_cash`, `units`, `prices`, `fees`, `mark`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Capitalize purchase fees in pooled cost and subtract sale fees from proceeds. Relieve moving-average cost on each sale. Reject any path with borrowing or a short position.

## Interpret the result

Check that realized plus unrealized equals final equity less initial cash. Include remaining units, pooled cost and cash. Average cost is null after full liquidation.

The accounting convention differs from FIFO and specific lot identification. Corporate actions, external cash flows and accrued income are excluded.

If validation fails, surface the specific issue. Never replace missing observations with example values.
