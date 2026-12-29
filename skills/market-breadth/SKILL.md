---
name: market-breadth
description: "Compare advance-decline breadth with the direction of traded volume across a supplied universe of securities."
---

# Market breadth and volume

## Prepare the inputs

Use a cross-section of decimal simple returns and matching nonnegative traded volumes over the same time window. Keep the constituent universe and volume unit consistent.

Required fields are `returns`, `volume`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Count positive, negative and unchanged names. Normalize the count difference and the volume difference by the respective totals, including unchanged names.

## Interpret the result

Report both balances, how many names were flat and the share of volume in advancing securities. Explain any disagreement between the two measures.

Share volumes and dollar volumes weight securities differently. Results are sensitive to the coverage of the supplied universe.

If validation fails, surface the specific issue. Never replace missing observations with example values.
