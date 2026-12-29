---
name: stress-test
description: "Apply a simultaneous price shock to signed portfolio exposures and identify the positions that amplify or offset the modeled loss."
---

# Portfolio shock attribution

## Prepare the inputs

Align `exposures` in currency units, positive for long positions and negative for shorts, with decimal price `shocks` for the same assets. Use positive pre-shock portfolio `equity` in that currency, including any cash.

Required fields are `exposures`, `shocks`, `equity`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Multiply each signed exposure by its asset’s shock. Sum gains and losses separately and divide net P&L by initial equity. Report the first index with the largest loss, or null if there are no losses.

## Interpret the result

Show net P&L, offsets, worst contributor by zero-based index and ending equity. Reconcile initial equity plus all contributions to ending equity. Flag any nonpositive ending balance.

This is a deterministic linear scenario. Derivatives may require full repricing, and forced liquidations or currency moves can change realized results.

If validation fails, surface the specific issue. Never replace missing observations with example values.
